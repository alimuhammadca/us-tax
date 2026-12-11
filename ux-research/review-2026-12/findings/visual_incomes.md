# Incomes section - visual pass (review 2026-12-10)

Reviewer scope: every input screen in the sidebar's **Incomes** section as it renders - family-head tab (37 screens,
default + expanded) and the spouse-only captures (34 default, 13 expanded). Analysis only; nothing in the app was changed.

## How this was done, and its limits

- Screenshots `screens/incomes/*.png` and `screens/spouse/*.png` (1440x900 full page), measured data
  `data/metrics/<form-id>.<state>.json`. Tiles, montages and the two scripts are in `tiles/incomes/`
  (`tile.py`, `pairs.py`, `agg.py`; `agg.txt` = one block of measured numbers per screen).
- Looked at: all 37 family-head default screens at full resolution (2x2 montages); the expanded state of all 37
  (full resolution for 31; two-thirds scale for 9 list-driven ones: Farm income averaging, Farm rental, Income
  adjustments, Form 8611, Form 8828, Self-employment tax options, Tax treaty positions, Foreign income, Installment
  sales). For the six longest screens I read the first 3,400 px of each closely and the rest of Business income and
  Capital gain/loss to the end; the tails of Farm income, Rental, Other tax items, Depreciable assets and Tips repeat
  the same blocks and were checked from the metrics only.
- Spouse: 18 of 34 default captures looked at (two-thirds scale), all 34 compared number-for-number against the
  family-head copy by script; expanded Employment and Social Security looked at; expanded IRA, Pension, Tips, Capital
  gain/loss, Dividend, Other incomes, Interest, Medicaid compared from metrics only.
- "Expanded" = every Yes/No answered Yes and every Add pressed once or twice, nothing typed. So: no filled boxes, no
  validation errors except the ones a Yes triggers, lists show 1-3 items. Interest (1,350 px), Medicaid (977 px),
  Uncollected Social Security (856 px) and Combat pay did **not** open their deeper sections in the capture (a first
  Yes stops them, or they need a statement); their long states are not seen here.
- Numbers are CSS pixels at 1440x900 unless stated. Contrast ratios are computed from the colours in the metrics
  against white. Dependent-tab captures are not in this file's scope.
- Where a cause is named (a class, a wrapper), I read the template to confirm it; no file was edited.

Counts: 31 findings - High 7, Medium 14, Low 10.

---

## A. The two generations, side by side

### VI-1 Two looks in one section: 25 list-driven screens share one layout, 10 hand-built screens each have their own
Screen(s): all 37 | Kind: Consistency / UI | Severity: High
What the user sees: going down the sidebar the look changes from screen to screen. Measured on the expanded captures:

| Element | List-driven (25 screens - e.g. Business income, Rental, HSA, Other tax items) | Hand-built (10: Employment, Tips, Medicaid, Uncollected, Interest, IRA, Pension, Adoption, Child care, Other earned income) |
|---|---|---|
| Section box | white card, padding 20/24, radius 16, 1 px `#e5e7eb` - on all 25 | same card on 7; **none at all** on Child care (padding 0, no border) and on Employment's second section; grey card radius 9.6, border `#cbd5e1`, padding 16/20 on Uncollected |
| Section title | 15.7 px / 700 Sora `#0f172a` - one style | 15.7 px on 7; 16 px black on Child care and Employment section 2; a 16.8 px **question** as the title on Uncollected; no title on the Tips gate |
| Question / box label | 12.8 px / 600 `#475569`, above the box - 100% of 1,400+ labels | 12.8 px on IRA, Pension, Tips; **16 px / 400 black** on Child care (all 45), Employment section 2 (5); two sizes mixed on Adoption (11 at 16 px, 10 at 12.8 px) |
| Yes/No circles | 20x20 green ring (PrimeNG) on all 25 | 20x20 on Employment, Pension; **16x16 blue browser radio** on Adoption, Tips, Other earned income, Uncollected; **13x13 browser radio** on Child care, IRA, Interest, Medicaid (and Dividend) |
| Gap Yes -> No | 24 px | 24 px on 3; about 4 px ("Yes" and "No" almost touching) on IRA and Medicaid |
| Text boxes | 41 px high, radius 8, grey fill `#f9fafb`, no visible border | same box, but also a native bordered number box (Adoption "Year the adoption became final", black 1 px border, 21 px high) and native date boxes (Employment 1, IRA 2+, Pension 2+) |
| Box widths | 3 columns of 298 at x = 57 / 379 / 702 (gap 24); 287 inside an item card; 621 or 943 when marked wide | 993 full card width for every text box on Child care; 943 / 919 one-per-row on IRA; 460 two-column on Tips; 304 three-column with a 16 px gap on Pension; 435 / 423 / 282 on Adoption (5 widths, 7 left edges) |
| Label -> box | 6 px | 0 px (Child care, Employment section 2), 6 (IRA, Tips), 10-14 (Adoption), 11 with a hint in between (Pension) |
| Question -> next question | 18 px (35 when a label wraps) | **0 px** on Employment (8 of 11), Child care (21 of 21), IRA (30 of 32); 14 on Pension; 44 on Tips |
| Section -> section | 48 px | 48 on 7; 0 / 4 / 12 on Child care; 0 on Employment |
| Hint text | under the box, 12.8 px `#64748b` (or green-link "pointer" line 13.6 px) | under the box (Employment, Tips), **between label and box** (Pension, 14 places), 16 px black paragraphs between question and radios (IRA, 3 places; Tips; Dividend) |
| Add button | grey outline, 31 px high, 13.3 px text, radius 8 ("Add a vehicle") | green outline PrimeNG 32 px / 14 px / radius 6 with a + icon (Child care, IRA, Other earned income); a full-width green bar (IRA "Add a conversion", 943 px); an **unstyled browser button** (Adoption "Add child") |
| Remove | red pill, 12 px, 1 px pink border, radius 999 | red text with no pill, 13.6 px (Child care, Tips, Adoption); green text with a bin icon (IRA, Other earned income) |
| Help icon | "i" in a circle, right end of the label row | same on 9; **"?" in a circle** on Adoption (22 of them); a second "i" in the section header on Other earned income |
| "On file" pills | none in the header | 6 screens, 3 positions, 4 colours (see VI-10) |
| Running total / banner | none | Interest (blue bar with capitals), Other earned income (indigo bar, "$0"), Adoption (amber pill, green estimate bar), Uncollected |
| Distinct font sizes per screen | 7-10 | 9-13 |
| Distinct background colours | 3-5 | 5-11 (Adoption 11) |

In between: Dividend income (shared cards and grid, but 13 px browser radios and 16 px section intros) and Combat pay
(shared card, own `<details>` bar).
Why it hurts: the five commonest screens (Employment, Interest, IRA, Pension, Tips) are all on the non-standard side,
so the user's first hour is spent in the inconsistent part of the product. The same control (a Yes/No) has three sizes
and two colours.
Suggested direction: **make the list-driven layout the standard** - it is the dominant one (25 of 37), it is the only
one with a single label style, one grid and one row rhythm, and it needs the least per-screen styling. Rebuild the 10 on
it. Before copying it, fix its own defects: VI-12 (label smaller than everything around it), VI-13 (48 px section gap),
VI-14 (every box the same width), VI-15 (select vs text box), VI-16 (pale notes). What is worth keeping from the
hand-built screens, as shared parts: the "Answered Yes based on 1 Form W-2" line, one "from your statements" block, and
one optional running total.
Shared by: 10 screens deviate (12 with Dividend and Combat pay); 15 with the spouse copies.

### VI-2 Child and dependent care renders with no form styling at all
Screen(s): `childcare-expenses`, `childcare-expenses-spouse` (`form-childcare-expenses.component.html`; the template has
no `form-view` wrapper - 0 occurrences) | Kind: UI | Severity: High
What the user sees (`childcare-expenses.expanded.png`): no section boxes - "Screening", "People you paid care for",
"Care providers" are bold black 16 px lines on the bare card, with a "Clear" pill floating at the right. Labels are 16 px
regular black (everywhere else 12.8 px semi-bold grey). "First name", "Last name", "Social security number", "Provider
name", "Provider address" and "Child's date of birth" are each a **993 px** box, one per row, while every money box is
181 px. Each label sits 0 px above its box and each box 0 px above the next label. Radios are 13 px browser radios.
The person rows have no title ("Provider 1" has one; the people do not) - only a "Clear / Remove" pair marks where a
new person starts. The show-password eye for the SSN floats in the middle of the row (x = 619 of 993), not at the box.
A checkbox ("This is your child who lived with you ...") touches the radio row above and the label below. At the bottom
two large green "+ Add person" / "+ Add provider" buttons (about 40 px high, 16 px text) sit side by side with no gap,
below smaller "+ Add another person" / "+ Add another provider" buttons (32 px) that do the same thing.
Why it hurts: it looks like a different, unfinished product, on a screen most parents will open. 3,942 px long
expanded, with 45 controls: the full-width one-per-row boxes cause the length.
Suggested direction: put it on the standard section / grid parts; name, SSN and amount on one row; one Add button per
list; a title per person ("Person 1" or the name).
Shared by: 1 screen, both tabs.

### VI-3 Employment: the "Chapter 11 bankruptcy" section falls outside the styled area
Screen(s): `employment-taxpayer`, `employment-spouse`, `employment-dependent`
(`form-employment-taxpayer.component.ts:99-508` is the styled `form-view` block; the Chapter 11 `<section>` at
`:511-550` comes after it closes) | Kind: UI | Severity: High
What the user sees (`employment-taxpayer.expanded.png`, `employment-spouse.expanded.png`, also in the default state):

| | "Your wages" (first section) | "Chapter 11 bankruptcy" |
|---|---|---|
| Box | card: padding 20/24, radius 16, 1 px border | none: padding 0, no border, no background |
| Left edge of text | x = 57 | x = 32 (25 px further left, flush with the screen title) |
| Title | 15.7 px `#0f172a` | 16 px black |
| Gap from the section above | - | 0 px: the title sits 1 px under the first card's bottom border |
| Question text | 12.8 px / 600 grey | 16 px / 400 black |
| Label -> control | 6-11 px | 0 px |
| Yes/No row -> next label | - | 0 px ("Date the chapter 11 case began" touches the radios) |
| Date | (none in this section) | browser date box "yyyy-mm-dd", 993 px wide for a 10-character date |
| Money | 943 px box, label above | two 181 px boxes; the second sits **on the same line as its label**, starting at x = 997, 30 px above where its label ends - the only label-beside-box on the screen |
| Long text | - | white textarea with a visible grey border, radius 6, 16 px text (the boxes above are grey, borderless, radius 8, 14.4 px) |
| Clear pill right edge | x = 1000 | x = 1025 |

Why it hurts: the last section of the most-used income screen looks broken, and it is visible to every wage earner
before any answer (it opens as soon as the wages question is Yes, which the saved Form W-2 answers automatically).
Suggested direction: move the section inside the styled block and use the shared date control; better, hide it behind a
"less common situations" entry (it applies to almost nobody).
Shared by: 1 screen, 3 tabs.

### VI-4 Answered Yes/No options are nearly invisible on Employment
Screen(s): `employment-taxpayer`, `employment-spouse` | Kind: UI / A11y | Severity: High
What the user sees: every "Yes" / "No" word on the screen is drawn in `rgb(226,232,240)` on white - contrast **1.23:1**
(needs 4.5:1). 16 such labels on the expanded screen. The chosen option is recognisable only by the green ring; the
unchosen "No" is a pale circle with pale text. On the other 24 screens with the same green radios the words are dark.
Why it hurts: the user cannot read which answer is which, least of all on a laptop in daylight. It reads as "disabled".
Suggested direction: one radio part with dark option text everywhere; reserve the pale look for real disabled states.
Shared by: 1 screen, 2 tabs (dependent copy not checked here).

### VI-5 Three sizes and two colours of Yes/No radio
Screen(s): see list | Kind: Consistency | Severity: Medium
What the user sees: 20x20 green ring, 24 px between options (26 screens: all list-driven + Employment, Pension);
16x16 blue browser radio (Adoption, Tips, Other earned income, Uncollected); 13x13 blue browser radio (Child care, IRA,
Interest, Medicaid, Dividend). On IRA and Medicaid "Yes" and "No" are about 4 px apart with 12 px text
(`ira-income-taxpayer.expanded.png`: "(o)Yes ( )No"), a click target of roughly 13x13 px. Uncollected spells the options
out ("Yes - at least one firm fits the description above." / "No - none of your work in 2026 fits.") and Pension does in
two places ("Yes, confirmed" / "Not yet"; "Yes - enter the exception below" / "No - the full 10% additional tax
applies").
Why it hurts: the commonest control in the product has no single look; the small ones are hard to hit.
Suggested direction: one Yes/No part (the 20 px one, with a click area at least 32 px high and the whole label clickable).
Shared by: 9 screens off the dominant style.

---

## B. Vertical rhythm

### VI-6 A Yes/No row is glued to the next question on the hand-built screens
Screen(s): Employment, Child care, IRA, Medicaid, Interest, Dividend, Other earned income, Adoption | Kind: UI |
Severity: Medium
What the user sees: gap from one question block to the next is **0 px** on Employment (8 of 11 gaps), Child care (21 of
21) and IRA (30 of 32). On Employment the "Yes  No" row is 20 px high and the next question's text starts directly
under it (`employment-taxpayer.default.png`: "Yes No" at y = 443, "Are you missing one or more Forms W-2 ..." at
y = 461), so the answer looks as if it belongs to the question **below** it. The list-driven screens leave 18 px and a
pitch of 66 px per Yes/No question.
Why it hurts: the eye pairs a control with the nearest text; here the nearest text is the wrong question.
Suggested direction: question-to-question gap must be clearly larger than label-to-control gap (for example 6-8 px
inside a question, 20-24 px between questions) - everywhere.
Shared by: 8 screens.

### VI-7 Label, hint and box come in three different orders
Screen(s): Pension, IRA, Tips, Dividend vs the list-driven screens | Kind: Consistency | Severity: Medium
What the user sees: (a) label - box - hint (list-driven, Employment); (b) label - **hint** - box on Pension (14
places: e.g. "Total after-tax contributions you made to this pension", then 4 lines of grey text, then the box; in a
three-column row the three boxes end up at three different heights - y = 969 / 952 / 969 in
`pension-annuity-income-taxpayer.expanded.png`); (c) label - 16 px black paragraph - radios on IRA ("Only one can be
excluded in a lifetime. If one was made in an earlier year, this one is taxable on line 4b." is larger and darker than
the question it explains).
Why it hurts: boxes in one row no longer line up, and the explanation shouts louder than the question.
Suggested direction: one order (label, control, hint); hints of more than one line go behind the help icon.
Shared by: 4 screens.

### VI-8 Section gap is 48 px on the family-head tab and 24 px on three spouse screens
Screen(s): all list-driven screens; `ira-income-spouse`, `pension-annuity-income-spouse`,
`social-security-benefits-spouse` | Kind: UI / Consistency | Severity: Low
What the user sees: 48 px of empty space between section cards on 33 of 37 screens (the shared stylesheet gives the
column a 24 px gap **and** each following section a 24 px top margin - `styles.scss:164-183`). On the three spouse
copies the gap is 24 px, so the same screen is visibly tighter on the spouse tab. Inside a card the padding is only 20
px, so the space between two cards (48) is more than twice the space between the card edge and its content.
Why it hurts: wasted height on already long screens - Pension has 15 such gaps (720 px, almost one window), Income
adjustments 11 (528 px), Other tax items 7.
Suggested direction: 24 px (or 16) everywhere.
Shared by: 33 screens at 48; 3 spouse screens at 24; Child care and Employment at 0-12.

### VI-9 The bottom buttons are in a different place on every short screen
Screen(s): the 26 screens that open with a single question | Kind: UI | Severity: Low
What the user sees: Reset (left, 110x42) and Save (right, 110x42) are always at the same x, but their height on the
page follows the card: Save is at y = 509 on Business income, 545 on Business property sales, 562 on HSA, 599 on
Income adjustments, 650 on Adoption, 669 on Interest, 751 on Uncollected. Below them 150-350 px of grey page is empty.
On long screens they are only at the very end (after 8,709 px on Business income - 10.8 windows).
Why it hurts: the user hunts for Save each time; on long screens there is no way to save without scrolling to the end.
Suggested direction: a button bar fixed to the bottom of the window on every input screen.
Shared by: all 37 (the bar is never fixed).

---

## C. Boxes

### VI-10 "On file" pills: 6 screens, 3 positions, 4 colours, 2 sizes
Screen(s): Employment, Tips, Medicaid (right of the title); Adoption, Child care, Uncollected (own row under the
title); Other earned income (three pills right after the title, same line); IRA, Dividend, Social Security (inside a
section, 16 px text) | Kind: Consistency | Severity: Medium
What the user sees: "Forms W-2 (Wage and Tax Statement) on file: 1" in green 12.8 px on five screens, in **grey** on
Uncollected; a zero count in **red** ("Employer adoption benefits in Form W-2 box 12, code T: 0", "Forms 1099-R on
file: 0", "Forms 1099-MISC on file: 0", "Forms SSA-1099: 0") although having none is the normal case; blue on
Uncollected ("Social security wages on Forms W-2: $1,000"). On `social-security-benefits-spouse.expanded.png` the two
counts have lost their pill styling altogether and run together as plain black text: "Forms SSA-1099: 0Forms
RRB-1099: 0".
Why it hurts: red means "error" everywhere else; a zero is not an error. The spouse copy looks broken.
Suggested direction: one "From your statements" block in one place; neutral colour for a count, never red for zero.
Shared by: 10 screens.

### VI-11 Screens with their own boxes inside boxes
Screen(s): Adoption, Tips, Interest, Other earned income, Pension, Uncollected | Kind: UI | Severity: Medium
What the user sees: Adoption (`adoption-expenses.expanded.png`) - section card > "Child 1" card > grey panel "Adoption
credit details for this child" > blue-bordered "What counts as a qualified adoption expense?" bar and a green estimate
bar: four levels, left edges at x = 57, 82, 94 and 106. Tips - employer card > grey panel "Any of these less common
situations apply?" > indented boxes at x = 98. Interest - section > left-barred grey panel > blue note panel. Coloured
panels in use on these six screens: green (auto-answer, estimate, statement amount), blue (info, FBAR, running total),
amber (warning, recompute, upload reminder), orange (business-interest pointer), red (IRA age warning, Pension "Rollover
amount is required"), cyan ("Most people ..." tips on IRA), indigo (Other earned income total). The list-driven screens
use white item cards only, one level deep, and coloured text instead of panels.
Why it hurts: each added frame costs 17-25 px of width per side and a new left edge; the user cannot tell which colours
carry meaning.
Suggested direction: at most section > item card; three note looks only (information, warning, error).
Shared by: 6 screens.

### VI-12 The question is the smallest text on the screen
Screen(s): all list-driven screens, and the hand-built ones that use the shared label | Kind: UI | Severity: High
What the user sees: screen title 21.6 px; intro paragraph 14.7 px; section title 15.7 px; section intro 13.6-16 px;
green link lines 13.6 px; **question and box labels 12.8 px**; hints 12.8 px. On Interest and Dividend the section
intro ("Interest from banks, bonds, savings bonds and similar investments is usually reported on Form 1099-INT ...") is
16 px with 26 px line spacing, directly above a 12.8 px question. On the gate-only default state of 26 screens the one
thing the user must read and answer is the smallest line in the card.
Why it hurts: hierarchy is upside down - explanation is large, the question is small; 12.8 px semi-bold in a 943 px
line (up to 150 characters) is hard to read on a 1366 laptop.
Suggested direction: questions 15-16 px dark; notes and hints 13-14 px grey; never a note larger than its question.
Shared by: all 37.

### VI-13 Every box in a row is the same width, whatever goes in it
Screen(s): all list-driven screens; examples below | Kind: UI | Severity: Medium
What the user sees:
- Rental (`rental-income-taxpayer.expanded.png`): "Address (number and street)", "Apt. no.", "City or town", "State",
  "ZIP code" are five stacked boxes of **621 px** each - a 2-letter state and a 5-digit ZIP in the same box as a street.
- Business income: "Business code (6 digits)" 298 px; "City, state and ZIP code" 298 px; "Principal business or
  profession" 621 px. One-word money labels ("Travel", "Supplies", "Taxes") each get 298 px.
- Capital gain/loss "Less common situations": 15 money boxes and "Exclusion percentage (50, 60 or 75)" at **943 px**
  each, one per row. IRA: all 19 money boxes at 943 / 919 px. Social Security: one money box at 943 px.
- Child care: money 181 px, everything else 993 px. Other tax items: all 51 boxes 460 px (two columns) - a different
  grid from the three-column screens for the same kind of amounts.
- Percent boxes 298 px with "100%" as placeholder (Depreciable assets, Lump-sum, Business casualties "60%").
- Money is left-aligned in every box on every screen; no "$" is shown in an empty box anywhere in these captures.
Why it hurts: width tells the user what is expected; here it tells nothing, and one-per-row full-width boxes make IRA
(129 px of page per control) and Pension (158 px) far longer than Business income (55 px).
Suggested direction: widths by content - money and dates about 180-200 px, ZIP 100, state as a select 80, percent 100,
names 300, descriptions wide; amounts right-aligned.
Shared by: all; about 10 screens show the extremes.

### VI-14 Rows do not line up when one label wraps
Screen(s): all three-column screens (Business income, Farm income, HSA, Archer MSA, Other incomes, Capital gain/loss,
Social Security, Depreciable assets ...) | Kind: UI | Severity: Medium
What the user sees: labels sit above boxes and wrap to 2-4 lines in a 298 px column, and the boxes are top-aligned to
the labels, so in one row the boxes stand at different heights: Business income "Advertising | Car and truck - leave
blank for the mileage rate | Commissions and fees" has boxes at y = 175 / 192 / 175; Other incomes "Gambling,
prizes ..." has all three rows ragged (2-line, 2-line, 1-line; then 1, 2, 2; then 2, 2, 3 lines); Depreciable assets
"Part of its use that is leasing it to, or providing it as pay to, someone who owns more than 5% of the business or a
relative of theirs (%) - blank if none" is 4 lines beside two 1-line labels (box 51 px lower). On Farm income about a third of the money rows are ragged (estimated from the picture). Inside item cards the first column's label is sometimes 14 px higher than the other two
(Capital gain/loss "Distribution 1": "Payer" at y = 291, "Nondividend distributions (box 3)" at 305; "Sale 1": "What was
sold" 816 vs "Reporting category" 829; Social Security "Earlier year 1").
Why it hurts: a grid of money boxes is scanned row by row; a ragged row reads as a mistake.
Suggested direction: bottom-align the boxes of a row (or reserve two label lines), and shorten labels - the detail
("leave blank for the mileage rate") belongs in the hint.
Shared by: about 15 screens.

### VI-15 A dropdown does not look like a text box
Screen(s): every screen with a select - Depreciable assets (12), HSA (12), Farm income averaging (6), Installment sales
(6), Foreign income (5), Business casualties, Business property sales, Social Security, Schedule H ... 18 screens |
Kind: UI / Consistency | Severity: Medium
What the user sees: text and money boxes - 41 px high, radius 8, grey fill, no border, 14.4 px text. Dropdowns - 39 px
high, radius 6, **white with a visible grey border**, 16 px text. Side by side in one row (Depreciable assets "The asset
| Used for", Schedule H "Employee's name | Cash wages paid in 2026 | Family member?") they look like parts from two
kits, and the dropdown's text is larger than the typed text. The treaty and bankruptcy textareas are a third look (white,
bordered, radius 6, 16 px). The shared date control is a fourth: grey box with a white bordered calendar button welded
to its right end.
Why it hurts: the bordered white control looks "active" and the grey borderless one "disabled" - the opposite of what is
meant - and the grey fill is only 1.05:1 against the white card, so empty boxes are hard to see at all.
Suggested direction: one field look for input, select, date and textarea (same height, radius, border, font size), with
a border that is visible (at least 3:1).
Shared by: 18 screens with selects; all screens for the faint box.

### VI-16 Pale grey text that carries instructions
Screen(s): all screens with section intros or link lines | Kind: A11y / UI | Severity: Medium
What the user sees: section intros in `#94a3b8` on white - **2.56:1** ("Add each Form 1099-DIV, 1099-B, 1099-DA,
1099-S, 2439 and Schedule K-1 you got under Statements. We take the amounts from them, so they are not typed again.";
on Installment sales the 4-line routing note under the gate; Pension has 15 of them). Green links `#10b981` on white -
**2.54:1** ("Add a Form 1099-R ->", every cross-screen link). Placeholders (`0.00`, "Freelance graphic design") about
2.4:1 on the grey fill. Passing: intro paragraph `#64748b` 4.76:1, labels `#475569` 7.58:1.
Why it hurts: the lines that tell the user where to enter something, and the links that take them there, are the
faintest text on the page.
Suggested direction: body grey no lighter than `#64748b`; a link green of at least 4.5:1 (or underline + dark text).
Shared by: all.

### VI-17 Examples in placeholders look like entered values
Screen(s): Business income, Rental, Farm income, Depreciable assets, Business casualties, Business property sales,
Like-kind, Form 8611, Farm rental, Capital gain/loss | Kind: UI | Severity: Low
What the user sees: "Freelance graphic design", "541430", "12-3456789", "210 Market St, Suite 4", "Dayton OH 45402",
"12 Elm St", "2B", "OH", "45402", "2022 Ford Transit van", "Ford F-150 pickup", "Duplex, 14 Erie St, Toledo OH",
"DR-4865", "100 sh. XYZ Corp", "2025" - a full fake address down the Rental property card. Tips uses instructions
instead ("Enter total cash/charge tips", "Enter FMV of non-cash tips"); most money boxes show "0.00"; whole-number boxes
show "0".
Why it hurts: at 2.4:1 the example is faint but still reads as a prefilled answer; a user may leave "OH" thinking it
is filled.
Suggested direction: no example placeholders in address or name boxes; examples in the hint when needed.
Shared by: about 10 screens.

---

## D. The longest screens

### VI-18 Where the length comes from
Screen(s): the 13 screens over 3,500 px expanded | Kind: UX / UI | Severity: High

| Screen | Expanded height | Windows at 900 | Controls | Page px per control | Main cause |
|---|---|---|---|---|---|
| Business income | 8,709 | 10.8 | 157 | 55 | 2 businesses x 4,018 px; each: 43 money boxes, 26 Yes/No, 9 text boxes |
| Farm income | 7,143 | 8.8 | 137 | 52 | 106 money boxes (2 farms) |
| Capital gain/loss | 7,117 | 8.8 | 91 | 78 | 32 Yes/No at 66 px each; 15 full-width boxes; 6 item-card lists |
| Rental & royalty | 6,373 | 7.9 | 86 | 74 | 26 Yes/No; address as 5 stacked rows; radio lists of 5 options, one per line |
| Pension | 5,842 | 7.2 | 37 | **158** | 16 sections (15 gaps x 48 = 720 px; 16 headers with 2-3 line intros = about 1,300 px); 4,749 characters of notes |
| Other tax items | 5,268 | 6.5 | 72 | 73 | 8 unrelated sections all open; 3,005 px before any answer |
| IRA | 5,012 | 6.2 | 39 | **129** | every box full width, one per row; 7 gaps; warning panels |
| Farm rental | 4,530 | 5.6 | 99 | 46 | 86 money boxes |
| Depreciable assets | 4,034 | 5.0 | 58 | 70 | 2 assets x 6 sub-groups |
| Child care | 3,942 | 4.9 | 45 | 88 | 3 people + 3 providers, one box per row at 993 px |
| Tips | 3,718 | 4.6 | 40 | 93 | 3 employer cards of about 1,000 px each |
| Income adjustments | 3,630 | 4.5 | 33 | **110** | 12 sections for 33 boxes; 11 gaps = 528 px |
| Social Security | 3,137 | 3.9 | 28 | 112 | 8 sections; 5 "did you get / have you entered" Yes/No |

Inside one business (4,018 px, `business-income-taxpayer.expanded.png`): "The business" 848 px, "Income" 398,
"Expenses" 738 + "Other expense 1" card 181, "Cost of goods sold" 396, "Home office" 88, "Vehicles" 45 + "Vehicle 1"
card 764, "Other questions" 574. The 26 Yes/No questions take 26 x 66 = 1,716 px (43% of the card) because each is a
full-width row holding two small circles; the 43 money boxes take about 1,200 px (15 rows of 81 px). Two short Yes/No
questions per row would save about 800 px per business; a compact expense table (label left, amount right, 44 px rows in
two columns) would save another 400.
Two kinds of long: **dense-long** (Business income, Farm income, Farm rental: 46-55 px per control - long because there
is a lot to ask) and **loose-long** (Pension, IRA, Income adjustments, Social Security: 110-158 px per control - long
because of section chrome, notes and full-width boxes). The second kind can be halved by layout alone.
Note: the capture shows 2 businesses, 2 farms, 2 assets, 3 employers because "Add" was pressed; a real one-business
filer sees about 4,700 px - still 5.8 windows.
Suggested direction: one entry (business, farm, property, asset, employer) per page or drawer, with its sub-groups as
steps or tabs; a list page showing one summary row per entry.
Shared by: 13 screens over 4 windows; 21 of 37 over 3 windows.

### VI-19 While scrolling a long screen nothing says where you are
Screen(s): Business income, Farm income, Rental, Farm rental, Depreciable assets, Capital gain/loss, Other tax items,
Pension, IRA | Kind: UX | Severity: High
What the user sees: only the top bar stays (the word "Incomes", 56 px) and the sidebar (the highlighted link, if it has
not been scrolled away among 37). The person tabs, the screen title and the bottom buttons scroll with the page
(buttons bar `position: static`). On Business income:
- The card title "Business 1" / "Business 2" (15.7 px, the same style as any section title) appears once per 4,066 px
  - once every 5 windows. In the 4 windows between, no text on screen says which business this is; the item is
  numbered, not named, even after a name is typed in "Business name, if it has one".
- The only landmarks are the sub-group titles - "THE BUSINESS", "INCOME", "EXPENSES", "COST OF GOODS SOLD", "HOME
  OFFICE", "VEHICLES", "OTHER QUESTIONS" - 13.6 px grey capitals with a hairline, **identical in Business 1 and
  Business 2**. Three stretches are longer than one 809 px window with no sub-group title visible at all: "The business"
  (848 px), "Vehicle 1" (764 px, plus the 4 vehicle questions after it) and "Expenses" at 1366x768.
- The sub-group title (13.6 px / 600 grey) is smaller and lighter than the nested card title inside it ("Vehicle 1",
  "Other expense 1": 14.4 px / 600 dark), so the hierarchy reads backwards: the child looks more important than its
  parent.
- A window in the middle of "Expenses" is 12-15 identical grey boxes with one- or two-word labels and "0.00"; a
  window in "Other questions" is 9 identical "Yes  No" rows. Nothing distinguishes one window from the next.
- The 4 questions after "Add a vehicle" ("Do you use five or more vehicles ...", "Is the evidence written?") sit at the
  card's left edge with no sub-title, so they read as part of "Vehicle 1"'s list or of nothing.
- The business card border is a 1 px `#e5e7eb` line on white (1.24:1) at the far left and right; when its top and bottom
  are off screen there is no visible container.
Same pattern on Farm income ("THE FARM / INCOME / EXPENSES / VEHICLES"), Rental ("THE PROPERTY / INCOME / EXPENSES /
DAYS AND PERSONAL USE / PASSIVE LOSS AND AT-RISK RULES / SALE"), Depreciable assets (6 sub-groups per asset).
Why it hurts: the user loses their place after any interruption, can type Business 2's expenses into Business 1, and
cannot jump to a part.
Suggested direction: a sticky strip under the top bar with the screen name, the current entry's name and the current
sub-group, plus a small in-page list of the sub-groups; item cards titled with the name the user typed; stronger
sub-group titles (dark, 15 px) and a visible card edge or a tinted header band per entry.
Shared by: 9 screens.

### VI-20 Sub-group titles with nothing under them, and loose notes between cards
Screen(s): Business casualties, Business property sales, Like-kind exchanges, Other incomes, Tips | Kind: UI |
Severity: Low
What the user sees: Business casualties - "GAIN ON THE REIMBURSEMENT" with its hairline is the last line of each
property card, with nothing below it (`business-casualties-taxpayer.expanded.png`). Business property sales - the line
"Not figured here: a securities or commodities trader's mark-to-market sales (section 475(f))." floats on the bare card
between "Add a sale" and the next section (the 150 px "section gap" in the metrics); Like-kind exchanges has the same
kind of orphan ("Not figured here: a qualified intermediary's default (Rev. Proc. 2010-14) ..."). Other incomes - the
button "Show less common amounts (Forms 2555, 8853, 8889, 5471, 8992, 461; 529, Coverdell and ABLE accounts)" (700 px
wide) sits alone between two cards. Tips - "Allocated tips (W-2 box 8)" is printed twice in a row, once as a 15 px bold
sub-title and again as the 12.8 px label under it.
Suggested direction: hide a sub-group title when its content is hidden; notes live inside a card.
Shared by: 5 screens.

---

## E. Smaller patterns

### VI-21 Gate screens: the default state is one small question in a large empty page
Screen(s): 26 of 37 default captures | Kind: UI / UX | Severity: Medium
What the user sees (`business-income-taxpayer.default.png` and 25 like it): top bar 56 px, person-tab row to y = 128,
title at y = 196, a rule, a 2-3 line intro, then one card with a section title that repeats the screen title
("Business income" under "Business income (E2E)"; same on Farm income, Rental, Dividend, Interest, Social Security,
Installment sales, Like-kind, Depreciable assets, Household employees, Income adjustments, Business property sales,
Business casualties, Farm rental, Farm income averaging, Foreign income, Low-income housing - 17 screens), a 12.8 px
question, two circles, then Reset / Save. The first answerable control is at y = 413 - 46% of a 900 px window, 54% of
768 - and everything below y = 560 is empty grey.
Why it hurts: 26 visits that are each one click plus a Save, each a full page load with a different card height.
Suggested direction: ask the 26 gates together as one checklist ("Which of these did you have in 2026?"), or let the
gate be answered from the list itself; drop the repeated section title.
Shared by: 26 screens.

### VI-22 A few gate screens show more than the gate before any answer
Screen(s): Depreciable assets, Rental & royalty, Self-employment tax options, Other tax items, Other earned income,
Employment | Kind: UX / UI | Severity: Medium
What the user sees: Depreciable assets default shows the gate card and, 48 px below, an open "Amortized costs" card
with an "Add an amortized cost" button; Rental shows "Residual interests in REMICs ... Most people have none." with "Add
a REMIC"; Self-employment tax options shows "Carried over from last year" with three money boxes; Other tax items opens
with 8 sections (3,005 px, 34 controls); Other earned income with 4 sections (1,446 px) of which two are grey
"No Form 1099-R looks like ..." panels; Employment shows 5 questions and the unstyled Chapter 11 section.
Why it hurts: on these screens a No to the gate does not make the rest go away, so "No" does not feel finished.
Suggested direction: nothing but the gate until it is answered; always-relevant carry-over amounts go on a "from last
year" screen.
Shared by: 6 screens.

### VI-23 Item cards: Clear and Remove in three styles, titles that are only numbers
Screen(s): all screens with repeated rows | Kind: Consistency | Severity: Low
What the user sees: list-driven - "Clear" grey pill + "Remove" red pill with a pink border, both 22 px high, 12 px
text, right-aligned; title "Business 1", "Sale 1", "Asset 2", "Earlier year 1", "Item 1", "Insured or period 2",
"Position 1 (Form 8833)". Child care, Tips, Adoption - "Clear" pill + bare red "Remove" text at 13.6 px. IRA
conversions and Other earned income foreign employer - no Clear, a green "Remove" with a bin icon, centred under the row
(IRA) or left under it (Other earned income), and the row has no title. Lump-sum - tabs "First distribution |
Participant 2 | Add another participant's distribution" and a 458 px wide red-outlined "Remove this participant's
distribution" button beside a text box. Remove (red) sits 8 px from Clear on every card.
Why it hurts: a destructive action in three looks and three places, next to a harmless one.
Suggested direction: one item-card header: the entry's own name, then a quiet overflow menu with Clear and Remove.
Shared by: about 20 screens.

### VI-24 Four ways to show "less common", all visible in the captures
Screen(s): Child care, IRA, Combat pay, Pension, Adoption, Other incomes, Capital gain/loss, Tips | Kind: Consistency
| Severity: Medium
What the user sees: a green text toggle with a filled triangle ("More than three people", "More than three care
providers", "Less common situations" on Child care); a **blue underlined link in the browser's default font** ("Any of
these less common situations apply?", "Where to find these numbers" on IRA - the only Arial text and the only blue
links on any Incomes screen); grey full-width disclosure bars ("What do "combat pay" and "earned income" mean?", "Where
to find these numbers", "Show me an example - how the exclusion ratio works" on Combat pay and Pension; a blue-bordered
one on Adoption); a wide grey button (Other incomes); an always-open section titled "Less common situations" (Capital
gain/loss, 1,400 px tall); a grey panel of checkboxes (Tips); a chevron at the right of the section header that
collapses the section (IRA "Traditional IRA basis calculation", "Roth IRA distribution details" - no other section on
any screen has one). Confirms IN-27 from the code review.
Suggested direction: one disclosure part.
Shared by: 8 screens.

### VI-25 Native date boxes beside the app's date control
Screen(s): Employment (1), IRA (2 seen), Pension (2 seen) vs the list-driven screens | Kind: Consistency | Severity:
Low
What the user sees: browser date box - lower-case "yyyy-mm-dd" in black, a small black calendar glyph inside the box,
43 px high, as wide as its column (993 px on Employment, 919 px on IRA, 304 px on Pension). App date control -
upper-case grey "YYYY-MM-DD", a separate white bordered calendar button at the right, 41 px. Both appear in one product
within two clicks. Confirms IN-16.
Shared by: 3 screens seen (8 components per the code review).

### VI-26 Pension: a four-option radio row does not fit its column
Screen(s): `pension-annuity-income-taxpayer` ("General Rule" section) | Kind: UI (broken) | Severity: Medium
What the user sees (`pension-annuity-income-taxpayer.expanded.png`): "How often are the payments paid" has four options
in a 304 px column: "Monthly", "Quarterly", "Twice a year" (wrapped onto three lines) and "Once a year", whose circle
and first word spill into the next column and **overprint its label** ("Once" is drawn on top of "Amount guaranteed to
a beneficiary or the estate (refund feature), if any"). Next to it "Do the payments continue to a survivor after you?"
wraps each of its three options onto 2-3 lines ("No - / single / life"). At 1366 px the column is narrower still.
Suggested direction: option lists of more than two go one per line or in a select; never in a third-width column.
Shared by: 1 screen (the spouse copy not viewed).

### VI-27 Help icons: one per label, 155 on one screen
Screen(s): all list-driven screens | Kind: UI | Severity: Low
What the user sees: an "i" in a circle (15 px, `#64748b`) at the right end of every label row - 155 on Business income,
115 on Farm income, 97 on Farm rental, 90 on Capital gain/loss, 86 on Rental - including "Advertising", "Supplies",
"Travel", "Utilities", "Taxes". For a full-width Yes/No the icon is 880 px to the right of the question it belongs to;
in a three-column grid it sits in the gutter and reads as belonging to the next column. Adoption uses "?" instead; a
handful of labels have no icon (Dividend holding card, Farm income livestock and vehicle cards, IRA conversion rows).
Why it hurts: when everything has help, nothing signals where help is needed; the far-right icon is detached from its
question.
Suggested direction: the icon directly after the label text, and only where the help adds something.
Shared by: about 25 screens.

### VI-28 Sub-headings inside a section come in four looks
Screen(s): Employment, Tips, Business income and the other entry screens, Adoption, Pension | Kind: Consistency |
Severity: Low
What the user sees: 13.6 px grey capitals with a rule (list-driven: "EXPENSES"); 15.2 px bold dark with no rule and 0 px
to the question under it (Employment "Household employee wages without a Form W-2 (Wage and Tax Statement)",
"Incarceration wages"; Tips "Other tip details", "Social security wage base (from Form W-2)") - larger than the section
title's own questions and almost the size of the section title (15.7); bold 14 px inside a grey panel (Adoption
"Adoption credit details for this child (shown because of the Yes above)"); capitals with a help icon and a shortened
rule (HSA "COVERAGE ON THE FIRST DAY OF EACH MONTH", Archer MSA "ANOTHER INSURED OR CARE PERIOD", Capital gain/loss "GAIN
PUT INTO AN OPPORTUNITY FUND IN 2018-2025, STILL DEFERRED"). Confirms IN-8.
Shared by: all multi-group screens.

### VI-29 Checkboxes: three looks
Screen(s): Depreciable assets, Like-kind, Business property sales (small 13 px green browser tick, 12.8 px label);
Capital gain/loss, Pension, Other incomes (20 px green PrimeNG box); Tips, Interest, Adoption, Child care (16 px
browser box) | Kind: Consistency | Severity: Low
What the user sees: on Capital gain/loss a 20 px tick box stands alone in a grid cell ("Bought at different times
(VARIOUS)") with no label above it, so it floats 13 px lower than the boxes beside it. On Pension the checkbox labels
are 2-line sentences of 30+ words.
Shared by: 10 screens.

### VI-30 Odd one-offs seen
Kind: UI | Severity: Low
- Like-kind exchanges, Lump-sum: the required star wraps alone onto its own line under the gate question ("... in 2024
  or 2025?" then "*" on the next line) - `like-kind-exchanges-taxpayer.default.png`.
- Installment sales: the 4-line pale note starts 0 px under the Yes/No row (elsewhere 10-12 px).
- Foreign income: "Use this Form W-2" is bold dark-blue text with no button shape, after a green link on the same line.
- Tips and IRA: notes in 16 px black body text ("These tips stay on Form 1040, line 1c but are not put on Form 4137
  ...") inside cards whose labels are 12.8 px grey.
- Adoption: "Net qualified expenses used for the credit" shows a bare bold "0" with no box, beside boxed amounts; "Done
  - collapse this child" is a green text link at the bottom right of the child card.
- Archer MSA: the nested "Insured or period 2" card is inset 13 px where every other nested card is inset 17 px.
- Other tax items: labels that are line numbers ("Schedule A line 9 - gross sales price", "Schedule A line 11 -
  unadjusted basis of the land") down a whole section.
- HSA: the 12 month selects are a 4-column grid (218 px) on a screen whose other rows are 3-column (298 px).
- Every spouse screen title ends in "(spouse)" in lower case where the family-head one shows the first name
  ("Employment income (spouse)"); the person tab reads "Spouse". (The test account has no saved spouse name; with a name
  this may differ - not seen.)
- Interest: the summary bar says "PROGRESS 1 of 1 sections" while two sections are on screen.

---

## F. Spouse-only captures

### VI-31 Spouse copies match the family-head layout, with four visible exceptions
Screen(s): 34 spouse captures | Kind: Consistency | Severity: Medium
What the comparison shows: for 30 of 34 the default capture differs from the family-head one only in wording (title,
"your spouse"). Exceptions:
1. Section gap 24 px on spouse IRA, Pension and Social Security vs 48 px on the family-head copies (VI-8).
2. Social Security (spouse): unstyled, run-together counts "Forms SSA-1099: 0Forms RRB-1099: 0" (VI-10); 6 sections vs
   8; no "Did you get a Form SSA-1099? / Have you entered it under Statements?" rows; the "Earlier year 1" card has 9
   fields in a different order with no "Whose benefits" select.
3. Pension (spouse) gate intro reads "Pension and annuity income includes regular payments from a company retirement
   plan, a government pension, or an annuity contract. It does not include income from self-employment." - different
   text and length from the family-head card, and "this year" instead of "during 2026".
4. Employment (spouse): the Chapter 11 block is broken the same way (VI-3); the pale Yes/No text too (VI-4); the blue
   "add a Form 4852" note is 3 lines instead of 2.
The person-tab row differs as expected ("E2E | Spouse", no "Add spouse", "Delete selected" enabled in red).
Why it hurts: a couple sees two slightly different products; see IN-23 in the code review for the cause (16 screens kept
as two files).
Shared by: 4 screens with visible differences; 16 at risk.

---

## G. Per-screen notes (2-4 bullets each; numbers from the expanded capture)

**Employment** (1,605 px, 13 controls) - VI-3, VI-4, VI-6. Bold 15.2 px sub-titles touch their questions. The green
statement bar ("Incarceration wages - Form W-2 ..., box 1 ... 1,000.00") is the best-looking element on the screen.
**Adoption expenses** (2,849 px, 21) - 4 nesting levels, 7 left edges, 11 background colours, "?" help icons, an
unstyled "Add child" button, a native bordered year box; "Married filing separately" card shown to a filer with no
filing status. Most custom screen in the section.
**Archer MSA / LTC** (3,001 px, 35) - standard layout; 5 sections; ragged rows from 2-line labels in 4 of 9 rows.
**Business casualties** (2,908 px, 29) - standard; empty "GAIN ON THE REIMBURSEMENT" title; two 621 px selects stacked.
**Business income** (8,709 px, 157) - VI-18, VI-19. Densest screen (55 px per control); 155 help icons.
**Business property sales** (3,012 px, 32) - standard; orphan note between cards; 6 sub-groups per sale.
**Capital gain/loss** (7,117 px, 91) - "Your statements" is 9 stacked Yes/No (590 px) that the app could answer;
"Less common situations" is 1,400 px of full-width boxes; 5 kinds of item card on one screen.
**Child and dependent care** (3,942 px, 45) - VI-2.
**Combat pay** (856 px, 0 controls) - a grey disclosure bar above the only card; the card holds one 16 px paragraph
(larger than any question elsewhere) and a Clear button with nothing to clear.
**Depreciable assets** (4,034 px, 58) - 12 selects beside grey boxes (VI-15); small-tick checkboxes; a 4-line label.
**Dividend income** (2,750 px, 26) - 16 px section intros over 12.8 px questions; 13 px radios; red "Forms 1099-DIV:
0" pill at 16 px; two near-identical rows of three boxes.
**Farm income** (7,143 px, 137) - 106 money boxes; a third of rows ragged; item cards without help icons.
**Farm income averaging** (2,240 px, 24) - standard; three year cards titled only "2023", "2024", "2025"; labels up to 4 lines.
**Farm rental** (4,530 px, 99) - standard; 86 money boxes; tightest screen (46 px per control).
**Foreign income** (1,966 px, 17) - standard; three 298 px country selects with wrapped labels; odd "Use this Form W-2".
**Household employees** (2,394 px, 21) - standard; 7 sections, two of them holding one 298 px box in a 943 px card.
**HSA** (2,387 px, 31) - standard; the 12-select month grid is clear and compact - a good pattern.
**Income adjustments** (3,630 px, 33) - 12 cards for 33 boxes; 528 px of gaps.
**Income earned in a US territory** (856 px, 2) - one select appears after Yes; nothing else seen.
**Installment sales** (2,493 px, 39) - standard; pale 4-line note glued to the gate.
**Interest income** (1,350 px, 5; deeper sections not captured) - capitals summary bar, orange pointer panel, nested
barred panel, 13 px radios, 16 px intros.
**IRA income** (5,012 px, 39) - VI-5, VI-6, VI-7, VI-13, VI-24. Amber, red and cyan panels; blue browser links; full-width
green "Add a conversion" bar; nested rows indented 24 px.
**Like-kind exchanges** (2,438 px, 33) - standard; star on its own line; orphan note.
**Low-income housing credit recapture** (2,123 px, 29) - standard; "Recapture tax (line 14): $0." as plain text result.
**Lump-sum distributions** (2,352 px, 15) - tab-like pills for participants (only screen); section titled "Form 4972";
orange inline warning; a 6-bullet list of exclusions in the card.
**Medicaid waiver** (977 px, 2; deeper sections not captured) - "Screening" title; "Yes No" 4 px apart; amber stop panel.
**Mortgage subsidy recapture** (1,479 px, 18) - standard; fits two windows; labels carry line numbers.
**Other earned income** (1,706 px, 5) - three pills beside the title; indigo total bar; 4 unrelated cards of which 2
are grey empty states; help icon in section headers.
**Other incomes** (2,968 px, 34) - standard; "Gambling, prizes and other income" is the most ragged grid seen; one
prefilled value ("150.00") is dark while placeholders are pale - the only place the difference can be judged.
**Other tax items** (5,268 px, 72) - two-column 460 px grid (others use three); 8 cards open by default.
**Pension withdrawals** (5,842 px, 37) - VI-7, VI-18, VI-26. Two red "required" banners appear as soon as Yes is
clicked, before anything could be typed.
**Rental & royalty** (6,373 px, 86) - VI-13 (address); option lists of 5, one per line (good for reading, long).
**Self-employment tax options** (2,587 px, 25) - standard; carry-over card open before the gate is answered.
**Social Security** (3,137 px, 28) - standard; three Yes/No + select in one row (298 px each) wrap badly; red zero pills.
**Tax treaty positions** (2,495 px, 25) - two-column 460 px; white bordered textarea among grey boxes.
**Tips** (3,718 px, 40) - gate in its own grey panel with a 15 px bold question (no section title, no Clear);
instruction placeholders; duplicated "Allocated tips" title and label; nested grey panel.
**Uncollected Social Security** (856 px, 1) - grey card, question as heading, 120-word list before the radios, long
option texts; grey and blue pills.

---

## H. The dominant pattern, precisely (candidate standard)

Found on 25 of 37 screens; numbers are what is measured today, with the changes I would make in brackets.

- **Page**: white card on `#f1f5f9`-like page, padding 32, radius 12. Title h3 21.6 px / 700 Sora `#0f172a`, a hairline
  under it, intro 14.7 px `#64748b` with 20 px below.
- **Section**: white card, 1 px `#e5e7eb`, radius 16, padding 20 / 24. Title 15.7 px / 700 Sora. "Clear" pill at the
  right of the title row (56 x 22, 12 px, radius 999). Optional one-line intro under the title [raise from `#94a3b8`
  to at least `#64748b`]. Gap between sections 48 [24].
- **Question**: label above the control, 12.8 px / 600 `#475569` [15-16 px, dark]; help "i" 15 px at the far right of
  the label row [directly after the label]. Label to control 6 px (11 px to a Yes/No row). Question to question 18 px
  [20-24].
- **Yes/No**: 20 x 20 ring, green when chosen, options 24 px apart, option text 12.8 px / 600 dark. Full row height 66 px
  per question [allow two short ones per row].
- **Boxes**: 41 px high, radius 8, fill `#f9fafb`, no border [visible border], 14.4 px text, placeholder "0.00".
  Select: 39 px, radius 6, white, bordered, 16 px [same as the box]. Date: box + calendar button.
- **Grid**: content width 943; three columns of 298 with a 24 px gutter (x = 57, 379, 702); two columns of 460 (x = 57,
  541) on Other tax items, Treaty, Tips, Lump-sum [pick one]; "wide" = 621 or 943. Inside an item card: 287 (x = 74,
  385, 696). [Widths by content - VI-13.]
- **Sub-group**: 13.6 px / 600 grey capitals with a hairline, 12 px above, 6 px below [darker, 15 px].
- **Item card** (one repeated entry): 1 px border, radius about 12, padding 16; title 14.4 px / 600 ("Vehicle 1");
  "Clear" pill and red "Remove" pill at the right. "Add a ..." button under the list: grey outline, 31 px, radius 8,
  13.3 px.
- **Notes**: hint under the control 12.8 px `#64748b`; cross-screen pointer 13.6 px with green underlined links;
  auto-answer note italic blue; warning text orange (no panel).
- **Bottom bar**: hairline, 20 px, Reset (outline, left) and Save (pale indigo `#eef4ff` with indigo text, right), each
  110 x 42, radius 8 [fixed to the window; Save as the one solid button].

## I. The 10 worst screens (visual)

1. Child and dependent care - no styling (VI-2).
2. Employment - broken last section, unreadable answers, glued rows (VI-3, VI-4, VI-6).
3. Adoption expenses - 4 nesting levels, 11 tints, its own icons and buttons.
4. IRA income - tiny radios, full-width boxes, three coloured panels, browser-blue links, 5,012 px.
5. Pension withdrawals - 16 cards, hints above boxes, overlapping radio row, red banners on first click, 5,842 px.
6. Business income - 8,709 px with no way to know where you are (VI-19).
7. Tips - gate outside any section, nested grey panels, instruction placeholders, duplicated titles.
8. Other tax items - 3,005 px of unrelated cards before any answer; its own two-column grid.
9. Capital gain/loss - 7,117 px; 9 stacked bookkeeping Yes/No; 1,400 px "Less common situations".
10. Other earned income - pills, total bar and two empty-state panels for a screen almost nobody needs.

## J. Top 10 issues

1. VI-1 Two generations; the commonest screens are the non-standard ones. Standard = the list-driven layout.
2. VI-2 Child and dependent care has no form styling.
3. VI-3 Employment's Chapter 11 section sits outside the styled block.
4. VI-4 Yes/No text at 1.23:1 on Employment.
5. VI-19 No sense of place while scrolling the long screens.
6. VI-18 Length: 13 screens over 4 windows; half of it is layout (section chrome, one-per-row boxes, one Yes/No per row).
7. VI-12 The question is the smallest text on the screen (12.8 px).
8. VI-13 / VI-14 Boxes all one width; rows ragged when a label wraps.
9. VI-15 / VI-16 Faint boxes (1.05:1), dropdowns that look like a different kit, instruction text and links at 2.5:1.
10. VI-5 / VI-6 Three radio sizes; answers glued to the following question on 8 screens.

## Missing

- A fixed place indicator and in-page navigation for long screens (VI-19); a fixed Save.
- A summary row per entry (business, property, asset, employer): today an entry is either fully open or does not exist;
  there is no collapsed state showing "Business 1 - Freelance design - income 42,000" (only Adoption has a collapse, and
  only by a text link).
- Any filled, error, disabled or read-only field state in a consistent form: the captures show five different warning
  looks and no standard field-error look on the list-driven screens.
- A visible sign that a screen is finished or untouched (only Adoption has a "Complete" badge).
- A totals line for grids of amounts (30 expense boxes on Business income, no sum anywhere on the screen).

## What I did not look at

- Dependent-tab Incomes captures (8 screens).
- 1366x768 and 1920x1080 pictures (only Employment exists at those sizes; I used its numbers, not the images). The
  1366 measurement pass reports no sideways scroll and no clipped element on any Incomes screen.
- The deep states of Interest, Medicaid, Uncollected Social Security and Combat pay (not in the captures); screens with
  typed values, many list items, errors after Save, hover and focus states.
- The lower two-thirds of Farm income, Rental, Other tax items, Depreciable assets, Tips, Farm rental and Income
  adjustments as pictures (metrics only); 16 of the 34 spouse default captures and 11 of 13 spouse expanded captures as
  pictures (compared by script).
- Whether "$" appears in the currency-mode boxes once a value is typed (IN-15): empty boxes show "0.00" with no sign
  on every screen seen.
