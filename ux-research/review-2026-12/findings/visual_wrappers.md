# Visual pass: the UI around statement screens and tax-return forms (2026-12-10)

Reviewer: visual pass, area "wrappers". Analysis only. Everything here was looked at in the captured screenshots
(`screens/statements/*.png` 51, `screens/tax-return/*.png` 113 + 3 after-compute, `screens/dependent/dependent__*.png` 52 statement
captures, `screens/get-started/statements-select.default.png`, `screens/shell/sidebar.*`, `statement.*`, `tax-return.*`,
`dialog.statement-delete-confirm.png`) and measured from `data/metrics/*.json`. Contact sheets and detail tiles I made are in
`tiles/wrappers/` (`tr_top_00..18`, `tr_full_00..09`, `st_top_00..08`, `st_full_00..06`, `d_*.png`; scripts `sheets.py`, `extract.py`).

Conventions: all numbers are at 1440x900 unless a width is named. "Card" = the white rounded panel (1057 px wide, 32 px padding,
radius 12, content area x 376-1369). Screenshot y = metrics y + 57. The forms' own layout is frozen and not judged; section E lists
only what is visibly broken inside a form. Component file/line references are taken from `findings/statements_and_return.md` and
`findings/language.md` (not re-read by me) unless marked "grep".

Counts by severity: High 9, Medium 14, Low 10, plus 1 unrated evidence gap (34 findings).

---

## A. Statement screens (51 types, family-head tab; dependent tab identical)

### VW-1 The Entry bar is laid out three different ways at 1440, and breaks into two rows on almost every type at 1366
Screen(s): all 51 statement screens - `shell/shell.component.ts:391-401` | Kind: UI / Consistency | Severity: High

What the user sees: a row "Entry [dropdown] [+ Add another] [Delete] ............ [Upload statement]". The dropdown is as wide as its
text, and the text is the full form title plus "#1" ("Form 1099-PATR - Taxable Distributions Received From Cooperatives #1"), so the
row wraps differently per form (measured: dropdown 332-889 px wide, 51 different widths):
- **One row** (13 types; dropdown 332-438 px; card starts at y 134): 1095-B, 1097-BTC, 1098-T, 1098, 1099-C, 1099-DA, 1099-DIV,
  1099-INT, 1099-MISC, 1099-OID, 5498, W-2, W-2G. Upload sits at the far right (x 1191).
- **Two rows** (27 types; dropdown 445-620 px; card starts at y 189): Upload drops alone onto a second row and jumps to the far
  LEFT (x 368): 1095-A, 1098-C, 1098-E, 1098-Q, 1098-VLI, 1099-A, 1099-B, 1099-CAP, 1099-G, 1099-K, 1099-LS, 1099-LTC, 1099-NEC,
  1099-PATR, 1099-Q, 1099-QA, 1099-R, 1099-S, 1099-SB, 3921, 5498-ESA, 5498-QA, RRB-1099, SSA-1099, W-2AS, W-2GU, W-2VI.
- **Three rows** (11 types; dropdown 644-889 px, pushed to the right; card starts at y 244): row 1 "Entry" + dropdown right-aligned,
  row 2 Add another + Delete right-aligned, row 3 Upload left-aligned: 1042-S, 1095-C, 1099-SA, 2439, 3922, 5498-SA, RRB-1099-R,
  Schedule K-1 (1041), K-1 (1065), K-1 (1120-S), 499R-2/W-2PR.
- At 1366 the bar is 983 px wide and even Form W-2 (dropdown 374 px) wraps to two rows (`data/metrics/shell.statement.toolbar.w1366.json`:
  bar height 94 px, Upload at x 24, y 55). By the same arithmetic (row needs dropdown + about 615 px) only 5 types stay on one row
  at 1366 (1095-B, 1097-BTC, 1098-T, 1099-INT, 1099-C) and 46 wrap. At 1920 all fit. (1366 figure for W-2 measured; the other 50 computed.)

Evidence: `tiles/wrappers/st_top_00..08.png`, `screens/statements/1042-s.default.png`, `1099-int.default.png`, `1099-sa.default.png`.

Why it hurts: the same four controls are in a different place on each screen - Upload is top-right on 13 screens and top-left on 38;
the form itself starts 110 px lower on a K-1 than on a 1099-INT. Nothing lines up between two statements the user opens one after
the other. The three-row version spends 165 px on a toolbar before the title.

Suggested direction: fixed-width dropdown (about 320 px) that shows a short name ("#1 - payer name", see VW-3); the three buttons in a
fixed order and position; Upload promoted out of the toolbar (see VW-2). One row at every width from 1366 up.

Shared by: 51 (+51 on each dependent tab).

### VW-2 Upload is the fastest path but is the weakest thing on the screen
Screen(s): all 51 | Kind: UI / UX | Severity: High

What the user sees: "Upload statement" is an outlined button, green text `rgb(16,185,129)` on white with a pale green border
`rgb(167,243,208)`, 186x39 px, floating outside the card on the grey page background. Same look as "Add another". No drop area, no
word on what can be uploaded. The first thing inside the card is the instruction "Enter the information exactly as it appears on
your Form 1099-INT." - typing, not upload. No instruction on any of the 51 screens mentions upload.

Measured: green text on white = contrast 2.5:1 (on the page grey 2.3:1); "Delete" red `rgb(239,68,68)` on white 3.8:1. All three
toolbar buttons are below the 4.5:1 needed for 16 px text; the border is nearly invisible.

Why it hurts: the user's eye lands on the big IRS form and starts typing 30 boxes; the one action that saves time looks like a
minor option and moves around (VW-1).

Suggested direction: a clear upload strip inside the card above the form ("Add a photo or PDF of this form - or type it in below"),
solid or strongly outlined button, darker green or the brand indigo for text; keep Add/Delete as quiet secondary actions.

Shared by: 51.

### VW-3 The form's name is shown five times; the copy is only "#1"
Screen(s): all 51 | Kind: UI / Language | Severity: Medium

What the user sees on Form W-2 (`screens/shell/statement.entry-picker-open.png`): sidebar row "Form W-2 - Wage and Tax Statement",
under it in grey "Wage and Tax Statement" again, the Entry dropdown "Form W-2 - Wage and Tax Statement #1", the card title
"Form W-2", and the form's own header "Form W-2 Wage and Tax Statement". The open dropdown lists "Form W-2 - Wage and Tax
Statement #1" - with two W-2s the only difference is "#1" / "#2"; the employer's name is not shown.

Why it hurts: the long repeated name is what makes the toolbar wrap (VW-1) and the sidebar tall (VW-13), while the one thing the
user needs in the picker - which employer or bank - is missing.

Suggested direction: the picker shows the payer/employer and an amount ("#1 - Acme Corp - $52,300", "#2 - not filled in yet"); the
title carries the name once.

Shared by: 51.

### VW-4 Card title: three type styles and four name formats
Screen(s): 51 | Kind: Consistency | Severity: Medium

Styles (measured):
- 45 screens: h3 21.6 px / 700 / `rgb(15,23,42)`, margins 21.6 / 21.6, hairline rule under it.
- 5 screens (W-2, W-2AS, W-2GU, W-2VI, 499R-2/W-2PR): 18.7 px / 700 / pure black, margins 18.7; no rule. The most used statement
  in the product has the smallest title.
- 1 screen (1042-S): 21.6 px but margins 0 / 0, so the title sits 32 px from the card top instead of 53.6 px.

Name formats:
- "Form X — Full Name" (long dash) 32; "Form X (Full Name)" 10 (1095-A/B/C, RRB-1099, RRB-1099-R, SSA-1099, W-2AS "(American
  Samoa)", W-2GU "(Guam)", W-2VI, 499R-2/W-2PR); number only 5 ("Form 1042-S", "Form 3921", "Form 5498", "Form W-2", "Form W-2G");
  short hyphen 4 ("Form 1099-MISC - Miscellaneous Information", the three "Schedule K-1 (Form 1041) - Beneficiary's Share of
  Income, Deductions, Credits").
- The title and the sidebar disagree on wording for the same form: title "Form 2439 — Undistributed Long-Term Capital Gains",
  sidebar and dropdown "Form 2439 - Notice to Shareholder of Undistributed Long-Term Capital Gains"; title "Proceeds From Broker and
  Barter Exchange Transactions", sidebar "Proceeds from Broker Transactions".
- Two titles wrap to two lines (1099-R 54 px, 3922).

Why it hurts: five number-only titles give a non-tax person no idea what the paper is ("Form 3921"); the mix reads as unfinished.

Suggested direction: one title component: plain name first, form number second, one style, taken from the same list as the sidebar.

Shared by: 51.

### VW-5 Instruction line under the title: 1 to 4 lines, grey, with developer wording on 17 screens
Screen(s): 51 (`<p class="instructions">`) | Kind: UI / Language | Severity: Medium

What the user sees: grey text 15.2 px `rgb(107,114,128)` (contrast 4.8:1, fine), full card width (993 px = about 150 characters per
line - too long to read comfortably). Height: one line on 29 screens, two lines on 14, three on 3, four lines on 5 (1095-C 489
characters, SSA-1099 475, RRB-1099-R 419, RRB-1099 386, K-1 1120-S 357). 1095-A and 1095-B use a different grey and size (14.7 px
`rgb(100,116,139)`).
Seen wording: "the app will normalize formats" on 17 screens (1095-A/B/C, 1098-E, 1099-A/B/C, 3921, 5498, RRB-1099, RRB-1099-R,
SSA-1099, W-2, W-2AS, W-2GU, W-2VI, W-2G), with the example `"$1,234.56", "USD 1234.56", "(1,234.56)"` on 10 of them. W-2AS / W-2GU
/ W-2VI say "If a box is blank on your W-2" (wrong form). 2439 says "If a field is blank on your statement/form copy". K-1s say
"The form drawn below follows the IRS draft of the 2026 form".

Why it hurts: the first line a user reads is either empty of help ("exactly as it appears") or a paragraph of tax rules
("Box 5 (Net SSEB) equals Box 3 minus Box 4 and may be negative; use Box 5 (not Box 3) in IRS Pub. 915 worksheets").

Suggested direction: one fixed sentence, max 90 characters wide, same on all 51; form-specific rules behind a help icon.

Shared by: 51 (confirms SR-15 visually).

### VW-6 How the form sits in the card: three placements, and blank space on the right of half of them
Screen(s): 51 | Kind: UI / Consistency | Severity: Medium

Measured from the left/right edge of the form's boxes (card content is x 376-1369):
- **Flush left, full width** (15): 1042-S, 1095-A, 1095-B, 1095-C, 1098, 1099-B, 1099-DA, 1099-INT, 1099-K, 1099-MISC, 1099-NEC,
  1099-R, 1099-S, W-2G, 499R-2/W-2PR.
- **Flush left, narrower than the card** (26): form ends at x 1120-1270, leaving 100-250 px of white on the right only: 5498-ESA
  (ends 1120), 1098-E, 1099-DIV, 1099-OID, 1099-PATR (1160), 1099-QA, 1099-CAP, 1099-G, 1099-LS, 1099-LTC, 1099-Q, 1099-SA, 1099-SB,
  3921, 3922 (1200), 1097-BTC, 1098-C, 1098-Q, 1098-VLI, 5498-QA, 5498-SA, 5498 (1220), 1098-T, 1099-A, 1099-C (1240), 2439 (1270).
  The title, the rule and the instruction run the full width, so the form looks pushed to one side.
- **Centred** (10): W-2, W-2AS, W-2GU, W-2VI (816 px wide, x 465-1280, drop shadow), SSA-1099 (900 px), RRB-1099 and RRB-1099-R
  (inside an extra bordered box with its own second title), K-1 x3 (a small page about 730 px wide, no border; the form's content is
  drawn at roughly 60% of the size of the other statements - see `tiles/wrappers/st_full_05.png`).
- Form 1095-C has a sideways scrollbar inside the card at 1440 (form 1,040 px in a 989 px box).
- The Save button is centred in the card (x 818-928), so under a left-aligned narrow form it is not centred under the form.

Why it hurts: three alignments for one kind of screen; the white gap on the right looks like something failed to load.

Suggested direction: centre every statement form in the card with one maximum width; never an inner scrollbar at 1366 or more.

Shared by: 51.

### VW-7 Questions the app adds under the IRS form: three unrelated styles, one of them red
Screen(s): 9 - 1099-B, 1099-DA, 1099-K, 1099-MISC, 1099-NEC, 3921, K-1 (1041), K-1 (1065), K-1 (1120-S) | Kind: UI / Consistency |
Severity: High

What the user sees (`tiles/wrappers/d_st_bottoms.png`):
- 1099-MISC / 1099-NEC / 1099-K / 3921: a 13 px native checkbox with a **red** label - "The amount in box 3 is tips I received (for
  the qualified tips deduction, Schedule 1-A)", "I sold these shares in 2026 (the year I exercised the option)" - 12 px above the
  Save button, 36 px below the form. Red reads as an error message.
- 1099-B / 1099-DA: black label "Form 8949 correction code(s), if this sale needs one (B, D, E, L, N, O, T, W) - optional", a
  browser-default text box 512x21 px with square corners, then a 5-line grey note limited to about 640 px.
- K-1 x3: two bordered cards (radius 8, bold 16 px question "Did you materially participate in this business activity?", grey note
  with "(§469)", native radios; "Your stock and debt basis in this S corporation before this year's losses (Form 7203) - optional"
  with a 177x21 px default number box), then a small outlined "Save" with a disk icon at the bottom RIGHT (86x39, radius 6).

Why it hurts: these are the only real questions on a statement screen, they decide tax treatment, and they are the least designed
part of the product: three looks, native controls 21 px high next to 39 px toolbar buttons, a red label that is not an error. On the
K-1 the Save button is in a different place, size and style from the other 48 statements.

Suggested direction: one "Questions about this form" block under every statement that needs it, built with the personal-screen
question component (same radios, boxes, notes); normal text colour; the same centred Save.

Shared by: 9.

### VW-8 Save button: three versions; nothing else at the bottom
Screen(s): 51 | Kind: Consistency | Severity: Low

- 45 screens: solid green "Save", 110x37, radius 8, centred, soft green glow, about 39 px below the form and 32 px above the card edge.
- 3 screens (1095-A/B/C): same but 34 px high and 49 px below the form.
- 3 screens (K-1s): outlined green, 86x39, radius 6, disk icon, right-aligned.
- White text on the green `rgb(16,185,129)` is 2.5:1 (the button measures as a gradient; ratio estimated from the flat colour).
- Personal screens end with "Reset / Save" or "Prev / Save / Next" bars; statements have neither Reset nor a way to the next
  statement or back to the checklist.

Suggested direction: one action bar shared with personal screens; darker green or indigo for contrast.

Shared by: 51.

### VW-9 A blue note about corrected W-2s sits between the instruction and the form on 4 screens
Screen(s): W-2, W-2AS, W-2GU, W-2VI | Kind: UI / Language | Severity: Low

What the user sees: a blue banner (13.6 px `rgb(30,64,175)` on `rgb(239,246,255)`, info icon): "Received a Form W-2C (corrected
W-2)? If it arrived before filing, just enter the corrected amounts here — no separate W-2C form is needed. If it arrived after
filing, you will need to amend your return via Form 1040-X, which is not supported by this application." It is the only banner of
this kind on any statement; with the 2-line instruction above it the W-2 form starts 250 px into the card.

Why it hurts: the most common statement opens with three blocks of text about an uncommon case, ending in "not supported".

Suggested direction: move behind a help link ("Got a corrected W-2?").

Shared by: 4.

### VW-10 First window: how much is chrome before the form
Screen(s): 51 | Kind: UI | Severity: Medium

Screen y where the IRS form starts (of 900): 1099-INT (one-row bar, one-line note) about 365; W-2 about 500; 1042-S (three-row bar)
about 405; K-1 (1120-S) about 615 - on that screen 68% of the first window is top bar, person tabs, three toolbar rows, a two-line
title and four lines of grey text. At 1366x768 add one more toolbar row for 38 types (VW-1).
Under every screen: a 47 px footer strip "Tax Year 2026 | Built Dec 10, 2026 08:43 PM" (build time shown to users) that makes even
a one-box screen scroll.

Suggested direction: one-row toolbar, one-line instruction, and the build stamp removed from the user-facing footer.

Shared by: 51.

### VW-11 Dependent tab: same wrapper, but the picker lives somewhere else
Screen(s): `screens/dependent/dependent__*.default.png` (51 statements + Select statements) | Kind: Consistency | Severity: Medium

What the user sees: the 51 dependent statement captures have the same sizes and the same wrapper as the family-head ones (same
three toolbar layouts, titles, Save). Differences: the person tab row shows "E2E | Sample"; and "Select statements" is the first
row INSIDE the dependent's Statements section, with no step bar, while for the family head it is step 4 of "Get started" with the
5-step bar above it (`tiles/wrappers/d_dep.png`).

Why it hurts: the same screen is reached from two different places depending on the person.

Suggested direction: one home for "choose your documents" on every tab (inside Statements is the more natural one).

Shared by: 52 dependent captures.

---

## B. "Select statements" picker and the sidebar lists

### VW-12 Picker: 51 equal checkboxes in 3 columns, 2.5 windows long, no search, common forms buried
Screen(s): `screens/get-started/statements-select.default.png` (2,026 px tall) - `forms/form-statements-select.component.ts` |
Kind: UX / UI | Severity: High

What the user sees: title "Select statements" (21.6 px), grey line "Choose which statement forms you want to work with. Only
selected forms appear in the Statements list." (14.4 px `rgb(123,128,135)`, 4.0:1), then five groups with 16 px headings and a rule:
"Employment & compensation" (10), "Investment & capital" (13), "Pass-through, estate & trust" (4), "Retirement & government
benefits" (12), "Other" (12). Each option is a borderless tile, bold "Form 1099-OID" and under it 12 px grey "Original Issue
Discount" (4.0:1). A ticked tile gets a 2 px green border and a pale blue fill. Group gap 28 px; heading to first row 12 px. Prev /
Next at the bottom (110x42; Prev outlined, Next navy).
- Form number is the bold line; the words are the small grey line - the opposite of what a non-tax person needs.
- Order inside a group is not by how common a form is: row 1 is "Form W-2, Form W-2GU (Guam), Form W-2VI (U.S. Virgin Islands)",
  row 2 "Form W-2AS (American Samoa), Form 499R-2/W-2PR, Form 1099-NEC". Four territory forms sit before 1099-NEC.
- "Other" holds some of the most common papers: Form 1098 (mortgage interest), 1098-T (tuition), 1098-E (student loan), 1095-A
  (marketplace insurance), next to 1042-S and 1098-VLI.
- No search box, no "3 selected" count, no "I don't know which form I have" help, no picture of a form. Unticked tiles have no
  border, so the 3-column grid looks like plain text; row heights are uneven (62 or 78 px) because descriptions wrap.
- Wording: "statement forms you want to work with" - the user does not want to work with forms; they have papers.

Why it hurts: this screen decides what the whole Statements section contains, and it asks the user to recognise form numbers.

Suggested direction: lead with plain names and a search ("W-2 from a job", "Bank interest (1099-INT)"); the 8-10 common ones first
as larger tiles; everything else under "More documents"; a running count; later, "upload anything and we will sort it".

Shared by: 1 screen (2 with the dependent copy).

### VW-13 Sidebar "Statements": each row is 62-111 px tall, title printed twice, icon stranded on its own line
Screen(s): `screens/shell/sidebar.section-statements.png` (51 rows = 4,368 px) - `service/statement-selection.service.ts:160-168` |
Kind: UI | Severity: Medium (High if a user selects many)

What the user sees (`tiles/wrappers/d_sb_statements.png`): "Form 1099-INT - Interest Income" (12.8 px `rgb(123,128,135)`) and under
it "Interest Income" again (11.5 px `rgb(152,162,179)`, contrast 2.6:1). When the label wraps - 39 of 51 rows - the document icon
sits alone on a line above the text ("[icon]" / "Form 1098-E - Student Loan Interest / Statement" / "Student Loan Interest
Statement"), so a row takes 4-6 lines. Measured row heights: 46 px (12 rows, label on one line), 82 px (24), 96 px (13), 111 px (2); ordinary sidebar rows are 26 px.
Order is alphabetical by the label, which puts "Form 499R-2/W-2PR - Puerto Rico Withholding Statement (Comprobante de Retención)"
first and "Form W-2" 40th. The same orphaned icon happens on long rows in Incomes and Deductions ("Business casualties and thefts
(Form 4684)", "Low-income housing credit recapture (Form 8611)").

Why it hurts: three selected statements take the space of ten ordinary links; the grey-on-white second line is hard to read and
adds nothing.

Suggested direction: one line per statement - plain name, number small ("Wages - W-2"), icon inline (flex, no wrap), W-2 first,
a count badge when there is more than one copy.

Shared by: every selected statement on every tab (confirms SR-13 visually).

### VW-14 Sidebar "Tax Return": 113 identical rows, numbers only, placeholder rows and "(E2E) / (spouse)" pairs
Screen(s): `screens/shell/sidebar.section-tax-return.png` (4,132 px), `sidebar.tax-return-open.viewport.png` -
`shell/shell.component.ts:1752-2252` | Kind: UX / Trust | Severity: High

What the user sees (`tiles/wrappers/d_sb_taxreturn.png`): 113 rows of 26 px, each with the same PDF icon and a bare number - "Form
172", "Form 461", "Form 982", "Form 1040", "Form 1040-NR", "Form 1040-SR", "Form 1040-SS", "Form 1062", ... "Schedule SE (spouse)".
Order is by number as text, so Form 1040 is 4th, after 172, 461 and 982, and the schedules come last (Schedule 1 is about 90th).
- 14 forms appear twice as "(E2E)" and "(spouse)" although this account has no spouse: 2555, 4137, 4563, 4852, 4972, 6765, 8606,
  8826, 8844, 8881, 8919, 8941, Schedule H, Schedule SE (28 rows).
- The owner is the first name for one and the lower-case word "spouse" for the other.
- All four main returns are listed together; rows for forms that are placeholders are there ("Form 4852 (E2E)", "Form 1116").
- Nothing marks which forms are in this return, which hold numbers, or which is open other than the 26 px highlight.
- Under the list, two links that do nothing: "Profile & preferences", "System setup".

Why it hurts: the section is open at sign-in, so the sidebar is 4.6 windows of form numbers; a user cannot find "my return".

Suggested direction: owner's requirement - only the forms in this return, Form 1040 first, then schedules, then other forms, each
with a plain name; a "Download all" action at the top of the section.

Shared by: 113 rows (confirms SR-16, SR-24 and SR-21 items 3, 7, 9 visually).

---

## C. Around a tax-return form (113 previews)

### VW-15 Nine different page heads above the form (variants with members)
Screen(s): 113 | Kind: Consistency / UI | Severity: High

Grouped by what is between the top of the card and the first IRS page (toolbar y / first page y from metrics):

| # | Variant | Count | Toolbar y | Members |
|---|---|---|---|---|
| A | Title "Form N — Full Name" (21.6 px, rule under it) -> toolbar -> page 816 px wide | 65 | 203 (58) / 230 when the title wraps (7) | 1040-NR, 1040-SR, 1040-SS, 2106, 2210-F, 2555 x2, 3800, 3903, 4136, 4547, 4562, 4563 x2, 461, 4684, 4797, 4835, 4868, 6252, 6765 x2, 6781, 7206, 7207, 7210, 8283, 8379, 8611, 8615, 8689, 8824, 8826 x2, 8828, 8829, 8833, 8844 x2, 8853, 8859, 8862, 8880, 8933, 8938, 8941 x2, 8959, 8960, 8990, 982, Schedule E, EIC, H x2, SE x2, 3-A; two-line titles: 1062, Sch A (1062), Sch A (4136), 5074, 8881 x2, 8958 |
| B | Title -> grey one-line description -> grey "empty" panel with bold heading -> toolbar -> page 918 px | 9 | 320 (8) / 340 | 2441, 6251, 8606 x2, 8814, 8995, Schedule 1-A, Schedule D, 8801 |
| C | Title with tight margins (0/12, so 21 px higher) -> empty panel -> toolbar -> page 918 px | 11 | 248-288 | 1116, 172, 4952, 4972 x2, 6198, 8396, 8582, 8834, 8911, 8912 |
| C2 | as C plus a description line | 1 | 288 | 8863 |
| D | Title = number + owner only ("Form 4137 (E2E)") -> empty panel -> toolbar -> page 918 px | 6 | 280-300 | 4137 x2, 8919 x2, 4852 x2 |
| E | **No title.** Empty panel is the first thing -> toolbar -> page 918 px | 10 | 180-200 | 2210, 8815, 8888, 8889, 8949, 8962, 8995-A, Schedule A, Schedule B, Schedule C |
| F | **No title, no text.** Toolbar is the first thing (y 103) -> page | 4 | 103 | Schedule 1, Schedule 2, Schedule 3, Schedule 8812 |
| G | Title -> (description) -> one-line grey panel with no heading -> toolbar -> page 816 px | 4 | 281-321 | 5329, 5695, Sch A (8936), Schedule R |
| H | One of a kind | 3 | 321 / 360 / 237 | Form 1040 (VW-16), Sch A (8911) (VW-17), 8839 (number-only title, description, no panel, heavier page shadow) |

So the toolbar is at 12 different heights (103 to 360 px from the content top) and the first page starts between screen y 202 and
438. The same two buttons and the same kind of page are never in the same place on two neighbouring forms.

Evidence: `tiles/wrappers/tr_top_00..18.png`.

Suggested direction: one frame for all 113: title line (plain name + form number + owner), one status line, toolbar fixed at the
right of the title row, page below - see "Dominant pattern" at the end.

Shared by: 113.

### VW-16 Form 1040 - the main screen of the product - is the odd one out
Screen(s): `screens/tax-return/tax-return-1040.default.png`, `.after-compute.png`, `screens/shell/tax-return.1040-top.png` -
`forms/form-tax-return-1040.component.html:1-20` | Kind: UI / Consistency | Severity: High

What the user sees (`tiles/wrappers/d_1040.png`):
- No title anywhere. The card opens with a grey bordered panel "Compare filing options — joint vs separate" (h4 16 px black), two
  lines of text and a centred green button "Compare filing options" (197x39) - shown on a return with no spouse.
- Then a full-width grey strip holding a different toolbar from the other 112 forms: "Save as PDF" is white with a grey border
  (elsewhere solid indigo), "Show all fields" is amber `rgb(254,243,199)` with a brown border (elsewhere slate), radius 8 (6.4),
  weight 600 (500), sticky. The debug button is the most colourful control on the screen.
- The page has a thick dark bar across its top edge (no other form has it), and the fillable areas are tinted teal; on the other
  forms they are pale lavender.
- Values are bold italic ("E2E", "Tester", "1 Main St"); on Schedules 1-3 the same name is grey monospace "E2E Tester"; on Schedule
  8812 numbers are right-aligned serif (VW-27).
- After compute nothing above the form changes: no "calculated on", no refund / amount-due line, no message (`.after-compute.png`
  is the same head).

Why it hurts: the screen a user will open most has no name, starts with a side feature, and shows its debug tool in the warning colour.

Suggested direction: same frame as every other form; the comparison moves to its own place (and only when there is a spouse); a
one-line result summary above the page.

Shared by: 1 (the most important one).

### VW-17 "Show all fields" is on all 113 forms, in three looks
Screen(s): 113 - `components/pure-pdf-preview.component.ts:55-58` + 43 pasted copies | Kind: Trust / Consistency | Severity: High

Verified: the button is present on **113 of 113** captured return forms (the code review counted 105 of 106 components).
- 111 forms: slate `rgb(71,85,105)` with white text, 114x29.4 px, 13.6 px / 500, radius 6.4, right of "Save as PDF", right edge
  on the card's content edge (x 1369).
- Form 1040: amber, bordered, sticky (VW-16). Pressed: every box turns amber with names like `taxpayer_first_name_middle_initial`,
  `filing_status_married_filing_jointly`, `us_citizen_or_work_authorized_spouse_no`, labels overflowing their boxes and each other,
  button becomes green "Hide all fields" (`screens/shell/tax-return.1040-show-all-fields.png`, `tiles/wrappers/d_1040_showall.png`).
- Schedule A (Form 8911): the two buttons are stacked, in the opposite order ("Show all fields" on top, "Save as PDF" under it),
  27.8 px high, next to a label "Attachment 1"; the empty-state text tells the user to press it: 'Use "Show all fields" to inspect
  the template field names.' (`tiles/wrappers/d_1040.png`, lower half).

Suggested direction: owner's requirement - remove from production; delete the sentence on Schedule A (Form 8911).

Shared by: 113.

### VW-18 Toolbar: small buttons that hang off the page edge; "Save as PDF" where the owner asked for Print
Screen(s): 113 | Kind: UI | Severity: Medium

Measured: "Save as PDF" 107x29.4 px, 13.6 px text, solid indigo `rgb(53,56,205)` (white text 8.1:1 - good). The pair is
right-aligned to the card content edge (x 1369) while the page under it is centred and ends at x 1280 (816 px pages, 70 forms) or
1332 (918 px pages, 38 forms): the buttons overhang the page by 89 px or 37 px. Gap toolbar to page 12 px (107 forms; 20 on 1040).
Toolbar buttons here are 29 px high; statement toolbar buttons are 39 px; the top bar "Compute return" is 40 px - three button
heights for primary actions. No Print, no page count, no zoom, no "Download all". Only on Form 1040 does the toolbar stay
visible when scrolling; on an 11-page form (3800, 8,303 px) the buttons are 10 windows away from the last page.

Suggested direction: one toolbar in the frame, aligned to the page's right edge or in the title row, sticky on all forms; "Print /
Save PDF"; add "Download all forms".

Shared by: 113.

### VW-19 Two page sizes for the same paper
Screen(s): 108 with a measured page | Kind: Consistency | Severity: Medium

Measured: 70 previews draw the letter page 816x1056 px (x 464); 38 draw it 918 px wide (x 414) - 12.5% larger: 1116, 172, 2441,
4137 x2, 4852 x2, 4952, 4972 x2, 6198, 6251, 8396, 8582, 8606 x2, 8801, 8814, 8815, 8834, 8863, 8888, 8889, 8912, 8919 x2, 8949,
8962, 8995, 8995-A, Schedules 1, 1-A, 2, 3, A, B, C, D. Five more use their own container (2210, 8839, 8911, Sch A (8911), Schedule
8812 - the last two inside a grey frame). The form number is also drawn in different type: heavy condensed on the 816 group
("4136"), light on most of the 918 group ("4137", "8889", "1116").

Why it hurts: clicking from Schedule 3 to Schedule 3-A the paper shrinks; the two groups look like two products. Schedule 8812 gets
a sideways scrollbar at 1366; Schedule 3-A has a label past the right edge at 1366 (`data/overflow_1366.csv`).

Suggested direction: one page width for all previews (816 fits 1366 without scrolling), one page shadow, one background.

Shared by: 113.

### VW-20 Titles: 15 forms have none; 11 show a bare number; three dashes; owner shown four ways
Screen(s): 113 | Kind: Consistency / Language | Severity: Medium

Verified from the screenshots (the code review said 20 without a title):
- **No title: 15** - Form 1040, Schedules 1, 2, 3, A, B, C, 8812, Forms 2210, 8815, 8888, 8889, 8949, 8962, 8995-A. (Schedule C
  prints its name as the heading of the grey empty-state box instead, 16 px slate.) The top bar says only "Tax Return".
- The code review also listed 4137 x2 and 8919 x2: those DO show a title, but number only. "Form 8862 statement" was not in the
  sidebar on this account, so not seen.
- **Number only: 11** - "Form 2441", "Form 5329", "Form 8839", "Form 8606 (E2E)", "Form 8606 (spouse)", "Form 4137 (E2E)", "Form
  4137 (spouse)", "Form 8919 (E2E)", "Form 8919 (spouse)", "Form 4852 #1 (E2E)", "Form 4852 #1 (spouse)".
- Long dash 78, short dash 7 (1116, 6251, 8801, 8814, 8995, Schedule 1-A, Schedule D), hyphen 2 ("Form 5695 - Carryforward of
  Residential Energy Credit", "Schedule A (Form 8936) - Clean Vehicle Credit Amount").
- Title margins: 85 at 21.6/21.6 (title 54 px below the card top), 13 at 0/12 or 0/8 (32 px below).
- Owner: "(You)" / "(Spouse)" on 2555, 4563, 4972; "(E2E)" / "(spouse)" on 4137, 4852, 8606, 8919; **nothing** on 14 screens that
  exist twice - 6765, 8826, 8844, 8881, 8941, Schedule H, Schedule SE: the two copies have identical titles and identical blank
  pages, so the user cannot tell whose form is open; and "Form 1116 – Foreign Tax Credit (Unknown)".
- 7 titles wrap to two lines (1062, Sch A (1062), Sch A (4136), 5074, 8881 x2, 8958).

Suggested direction: one title pattern for all, owner always as the person's first name, never "(Unknown)".

Shared by: 113 (refines SR-23).

### VW-21 "Not on your return": 10 heading wordings, 2 panel styles, and 71 forms with no word at all
Screen(s): 113 | Kind: Consistency / Language | Severity: High

Verified from the screenshots (the code review said 12 headings):
- Grey panel with a bold 16 px heading (`rgb(71,85,105)`, 7.2:1) and one or two grey lines - 38 screens, **10 wordings**:
  "No <form> data yet" 12 (2441, 6251, 8606 x2, 8801, 8814, 8889, Sch A (8911), 8995, Schedule 1-A, A, D);
  "<form> is not currently required for this return" 9 (172, 4952, 4972, 6198, 8396, 8582, 8834, 8911, 8912);
  "<form> is not currently attached" 6 (4137 x2, 4852 x2, 8919 x2); "No <form> data" 4 (1116, 2210, 8888, 8962);
  "<form> not currently required" 2 (8815, Schedule B); one each: "Form 4972 is not currently required for this spouse",
  "No Form 8863 output yet", "Form 8949 not yet computed", "No computed return yet" (8995-A), and Schedule C (form name as heading).
- One grey line in a panel, no heading - 4 screens (5329, 5695, Sch A (8936), Schedule R).
- **Nothing - 71 screens.** 65 of them show a completely blank IRS form with no sentence saying whether it is part of the return
  (all of variant A in VW-15, plus 8839); the other 6 hold data (1040, Schedules 1, 2, 3, 3-A, 8812).
- Every empty form still shows the solid indigo "Save as PDF" as the primary action - for a blank form that is not being filed.
- The panel and the blank form contradict each other: "Form 8582 is not currently required for this return" is followed by all 3
  pages of Form 8582.
- Texts seen with developer or tax wording: "This worksheet appears when a rental loss is limited by your amount at risk under
  §465."; "Schedule B appears when required by interest/dividend thresholds or related trigger conditions (Internal Revenue Code
  §6012; IRS 2026 Schedule B instructions)."; "Form 8949 prints when the return needs detailed capital-transaction reporting
  (Schedule D feeders). The blank template below shows the IRS layout for reference."; "No business is entered on this return, so
  there is no Schedule C. The blank IRS template below shows the form layout for reference."; "Upload Form 1095-A statements and
  complete the Premium tax credit intake form"; "Capital gains and losses from statements (1099-B) plus supplemental capital
  interview inputs."; "populate this form" (11 screens); "No Form 4137 ... data for this taxpayer yet".

Why it hurts: after a compute, 100+ blank forms look the same whether they are "not needed", "not computed yet" or "broken".

Suggested direction: with the list filtered to the forms in the return, one shared state remains: "Not calculated yet - choose
Compute return". Until then: one shared panel, one sentence in plain words, and no blank form or Save button under it.

Shared by: 113 (refines SR-27).

### VW-22 Grey description line under some titles: a sixth kind of text with no rule for when it appears
Screen(s): 15 - 2441, 5329, 5695, 6251, 8606 x2, 8801, 8814, 8839, 8863, Sch A (8911), Sch A (8936), 8995, Schedule 1-A, Schedule D |
Kind: Consistency / Language | Severity: Low

What the user sees: 14.7 px `rgb(100,116,139)` (4.8:1) under the title rule: "Dependent care benefits and qualifying persons.",
"Form 6251 is generated when AMT applies or when private activity bond interest creates an AMT adjustment.", "Simplified QBI
deduction — taxpayers under the income threshold who do not have specified-service or wage-limited businesses.", "No Tax on Tips,
Overtime, Car Loan Interest, and Enhanced Deduction for Seniors (P.L. 119-21, 2025 through 2028).", "This view shows one Schedule A
attachment for each vehicle placed in service during 2026." On 9 of the 15 the same thing is then said again in the empty panel
directly below ("Form 6251 is generated when..." / "Form 6251 is not currently required...").

Suggested direction: one optional plain-language line per form ("What this form is for"), written for non-tax people, or none.

Shared by: 15.

### VW-23 Long previews: up to 11 pages stacked with no way to move around; whole pages of IRS instructions
Screen(s): 113 | Kind: UX / UI | Severity: Medium

Measured: 47 previews are 1 page, 36 are 2, 13 are 3, 10 are 4, one 5, one 11 (Form 3800 = 8,303 px = 10.3 windows). Median 2,412 px.
12 previews are over 5 windows (1040-SR, 4136, Sch A (4136), 4684, 6765 x2, 8933, 4972 x2, 8801, 7207, 3800). Pages are separated
by a 28 px gap; there is no page number in the frame, no "page 2 of 4", no jump links, no back-to-top, and (except on 1040) the
toolbar scrolls away. Several previews include pages that are only IRS instruction text with no boxes - 4137 page 2, 8919 page 2,
4972 pages 2-4, 8396 page 2, 8880 page 2, 4868 (worksheet and payment-voucher text) - dense two-column small print
(`tiles/wrappers/tr_full_01.png`, `tr_full_02.png`).

Why it hurts: the user scrolls through pages of instructions that are not part of what is filed, to find page 2 of the form.

Suggested direction: frame shows "Page 1 of 3" with a small page strip; instruction-only pages left out of the on-screen preview.

Shared by: 66 multi-page previews.

### VW-24 First window: the form starts between 22% and 49% of the way down
Screen(s): 113 | Kind: UI | Severity: Low

Screen y of the first page top (of 900): variant F 202; variant A 301 (58 forms) or 328; E 279-299; C 347-387; D 378-398; B 418-438;
1040 428. Of that, 57 px is the top bar, 57 px the person-tab row, 32 px card padding; in variant A there is a 51 px empty band
between the title rule and the toolbar holding only the two small buttons.

Suggested direction: toolbar in the title row saves about 60 px on every form.

Shared by: 113.

### VW-25 Copy switcher, upload states, save-as-PDF result: not visible in any capture
Kind: UX (gap in evidence) | Severity: -

No capture shows a return form with more than one copy, so the copy-switch buttons ("Copy:", "Facility:", "You / Spouse" on 8889,
"Child:" on 8814) were not seen; Schedule A (Form 8911) shows a plain label "Attachment 1" (14 px, no control). No statement has two
entries, so the entry dropdown was seen with one row only. "Extracting...", the amber "auto-extracted" banner, "Verify & Save",
"Saved successfully" and "Save failed" were not captured. These need a second capture round with data.

---

## D. Checks requested: flagged from code, verified in the screenshots

| Item | Verdict | What was seen |
|---|---|---|
| Statement screens for Forms 8853 / 8889 showing labels like "Page1 0 F1 01 0" (L-41) | **Not reproduced** | Neither form is among the 51 types in the picker or the Statements sidebar on the family-head or dependent tab; no `data/metrics/*.json` contains "Page1 0". Form 2439, drawn by the same generic component, has proper labels ("1a Total undistributed long-term capital gains"). The ids are still wired in the shell (`shell/shell.component.ts:672-673, 1221-1222`, grep), so the screens exist but nothing on screen leads to them. Latent, not live. |
| 20 return forms with no title, including Form 1040 (SR-23) | **Partly confirmed: 15, not 20** | See VW-20. Form 1040 confirmed. 4137 x2 and 8919 x2 have a (number-only) title; "Form 8862 statement" was not listed on this account. |
| 12 different empty-state headings (SR-27) | **Confirmed as 10 heading wordings** + 4 heading-less panels + 71 forms with nothing | See VW-21. |
| Placeholder rows visible to users (SR-21) | **Confirmed** | Sidebar rows "Form 4852 (E2E)", "Form 4852 (spouse)", "Form 1116"; titles "Form 4852 #1 (E2E)", "Form 1116 – Foreign Tax Credit (Unknown)"; 28 owner-pair rows with no spouse; all four 1040 variants; "Profile & preferences" and "System setup" at the bottom of the sidebar. |
| Developer wording visible to users (SR-21, L-40) | **Confirmed** | 'Use "Show all fields" to inspect the template field names.' (Sch A (8911)); "The blank IRS template below shows the form layout for reference." (Schedule C); "The blank template below shows the IRS layout for reference." (8949); "supplemental capital interview inputs" (Schedule D); "Premium tax credit intake form" (8962); "populate this form" (11 screens); "the app will normalize formats" (17 statements); footer "Built Dec 10, 2026 08:43 PM" on every screen; watermark "TREASURY/IRS AND OMB USE ONLY DRAFT" printed across Schedule 3-A. Not seen (need a failure or a slow load): "Loading Form 1040 template…", "Failed to load ... layout", "PDF export failed". |
| "Show all fields" presence (SR-19) | **Confirmed on 113 of 113**, three looks | See VW-17. |
| Sidebar shows the statement title twice (SR-13) | **Confirmed** | See VW-13. |
| Overlapping boxes on Form 4136 / Schedule A (Form 4136) (63 each), Form 8582 (3), Form 1099-INT (1) | **Looked at: nothing visibly overlaps** | 4136: each rate cell has an invisible 5 px-wide box that overlaps the "gallons" box by 3.6 px; the user sees clean cells (`tiles/wrappers/d_4136.png`, magnified 5x). 8582: a 6 px sliver box next to the "1.00" ratio total on the Part VI, VII and IX total rows; not visible (`d_8582.png`). Harmless to the eye, but these slivers are tab stops for a keyboard user. |

---

## E. Visibly broken or odd inside a form (layout frozen - reported only)

### VW-26 Things that look wrong on the page
Kind: UI / Trust | Severity: Medium as a group

1. **Schedule 3-A** (`tax-return-schedule3a.default.png`, `tiles/wrappers/d_sched.png`): grey watermark "TREASURY/IRS AND OMB USE
   ONLY DRAFT" across the top of the page; the black CAUTION triangle overlaps the "Part I" bar (the word "CAUTION" is printed on top
   of "Part I"); at 1366 one label runs past the right edge.
2. **Schedule 1** (`tax-return-schedule1.default.png`): two empty checkboxes float in the dot leaders of line 3 ("Attach Schedule C
   . . □") and line 6, away from any label; on line 4 "4797" has a box in front of it and "4684" has none.
3. **Form 8949** (`tax-return-8949.default.png`, `d_misc.png`): the italic "Before you check Box A, B, C..." paragraph runs about
   35 px past the form's right rule.
4. **Schedule 8812**: page sits in a mid-grey frame (no other form except Sch A (8911)); sideways scrollbar at 1366.
5. **Form 8826**: lines 2 and 4 show "250" and "10,000" in grey monospace with separate "00" cents boxes on a blank form - reads as
   the user's data.
6. **Form 1040**: thick dark bar on the page's top edge; teal field tint (lavender everywhere else).
7. **Schedule 2** page 2: lower half of the page is empty white (short page drawn full height) - looks cut off.
8. **Form 8839**: no input boxes rendered at all (metrics: 0 controls), heavier drop shadow than other pages.
9. Printed years on blank 2026 forms: Form 4562 shows "2025"; Form 172 "(December 2024)"; several "(Rev. ...)" forms - expected for
   IRS revisions, but 4562's big "2025" next to a "2026" top bar will be read as a mistake.

### VW-27 Computed values are drawn in three typefaces
Screen(s): Form 1040, Schedules 1, 2, 3, 3-A, 8812, Form W-2 | Kind: Consistency | Severity: Low

Form 1040: bold italic sans, left ("E2E", "Tester", "111-11-1111"). Schedules 1, 2, 3, 3-A and Form W-2: small grey monospace, left
("E2E Tester", "150", "78", "1000.00"). Schedule 8812: serif, right-aligned, with a thousands comma ("1,150", "0"). The same person's
name looks different on page 1 of the return and on its schedules; money is left-aligned on four forms and right-aligned on one,
with and without commas ("1000.00" vs "1,150").

Suggested direction: one value style for every preview and statement: one face, money right-aligned with commas.

---

## F. Smaller points

### VW-28 "Delete" in the Entry bar and "Delete selected" in the person bar are 40 px apart and both red
Screen(s): 51 (`screens/shell/statement.entry-picker-open.png`) | Kind: UX | Severity: Medium
"Delete selected" (removes a PERSON, top right, pale red when disabled, solid red text on the dependent tab) sits directly above the
statement "Delete" (removes this copy). Same word, same colour, same icon, 40 px apart. Suggested: "Remove this W-2" / "Remove
person", and keep person actions out of the statement area.

### VW-29 Delete confirmation is a one-word dialog
Screen(s): `screens/shell/dialog.statement-delete-confirm.png` | Kind: UI / Language | Severity: Low
Title "Delete?", text "Delete the selected Form W-2 - Wage and Tax Statement entry? This will remove its data and cannot be undone."
Buttons Cancel / red Delete. "entry" and the missing employer name make it unclear which W-2 goes. Suggested: "Remove this W-2 from
Acme Corp?".

### VW-30 Top bar title says the section, not the screen
Screen(s): 164 | Kind: UI | Severity: Low
The largest text on the screen is "Statements" or "Tax Return" (top bar); the form's own name is 21.6 px or absent (15 return forms).
On those 15 screens nothing in the content area names what is open.

### VW-31 Hairline rule under titles is used on statements and returns but not on W-2s or title-less forms
Screen(s): 164 | Kind: Consistency | Severity: Low
45 statements and 98 returns have title + rule; 5 W-2-family statements have no rule; 15 returns have neither.

### VW-32 Empty-state panel geometry differs from the toolbar and the page
Screen(s): 42 | Kind: UI | Severity: Low
Panel: full card width (993 px), pale grey, radius 8, text inset 20 px (heading x 396 vs title x 376). Toolbar: right-aligned to
1369. Page: centred, 816 or 918. Three different left edges (376, 396, 414/464) in the first 300 px.

### VW-33 Statement colours: green means "add", "upload" and "save"; red means "delete" and "tips checkbox"
Screen(s): 51 | Kind: UI | Severity: Low
Green outlined = Add another and Upload; green solid = Save; red outlined = Delete; red text = an ordinary question (VW-7). The
brand indigo used for return-form actions does not appear on statement screens at all; the navy of "Compute return" appears on
neither. Suggested: one primary colour for the main action on every screen kind.

### VW-34 Picker and sidebar small grey text fails contrast
Screen(s): picker, sidebar | Kind: A11y | Severity: Medium
Picker description 12 px `rgb(123,128,135)` 4.0:1; sidebar links 12.8 px same colour 4.0:1; sidebar second line 11.5 px
`rgb(152,162,179)` 2.6:1; toolbar green 2.5:1 (VW-2).

---

## Missing (noticed in this area)

- **Download / print the whole return** - no control exists anywhere around the forms; each form has only its own "Save as PDF".
- **A summary above Form 1040** after compute: refund or amount due, date calculated, "inputs changed since" - nothing is shown.
- **Which forms are in my return** - no marker in the sidebar or the frame; "not needed" is said (inconsistently) only inside 42 forms.
- **Page navigation and zoom** for multi-page previews; a sticky toolbar.
- **Where a number came from** - no link from a line to the statement or answer behind it.
- **Upload area** with accepted file types and size; multi-file upload; "we read N boxes" feedback; the uploaded image beside the form.
- **Entry identity** - payer/employer name and amount in the copy picker and in the sidebar; a "blank / saved" mark per copy.
- **Next step from a statement** - no "next statement", no link to the input screen that the statement needs before it counts.
- **Statement status in the sidebar** - no tick or count next to a statement that has been entered.
- **Picker help** - search, "what does my form look like", a way to say "I don't know".
- **A shared empty state for a statement type with no copy yet** (today a blank form is created on open).

---

## The dominant pattern, stated precisely (candidate standard)

**Statement screen (45 of 51 match on title; 13 on the one-row bar):** Entry bar outside the card at content y 71: label "Entry"
13.6 px, dropdown 39 px high radius 6, "Add another" 144x39 and "Delete" 99x39 outlined 16 px with 12 px gaps, "Upload statement"
186x39 at the right edge. 24 px below it the card: white, 1057 px wide, radius 12, padding 32, shadow `0 1px 3px rgba(15,23,42,.05)`.
Inside: h3 21.6 px / 700 Sora `rgb(15,23,42)`, margins 21.6, "Form X — Full Name", hairline rule; one grey instruction line 15.2 px
`rgb(107,114,128)`, margin-bottom 16; the IRS-style form; 39 px gap; centred solid green "Save" 110x37 radius 8; 32 px to the card
edge; 47 px footer strip.

**Return form (58 of 113 match exactly; 65 with wrapped titles):** card as above, class `tax-return-card`, starting at content y
71; h3 21.6 px / 700 "Form N — Full Name" at y 125 with a rule; toolbar at y 203, right-aligned to x 1369: "Save as PDF" 107x29.4
solid indigo `rgb(53,56,205)` white 13.6 px / 500 radius 6.4, 8 px gap, second button 114x29.4; 12 px gap; pages 816x1056 px, white,
soft shadow, centred (x 464), 28 px apart.

To make these the standard, fix in the pattern itself: fixed-width dropdown and one-row bar; upload promoted; toolbar aligned to the
page and sticky; debug button gone; a status line slot under the title; one page width; contrast of the green and the small greys.

## The 10 worst screens in this area

1. **Form 1040** (return) - no title, side feature first, its own toolbar with an amber debug button, different page tint, no result summary.
2. **Schedule A (Form 8911)** - tells the user to press "Show all fields" "to inspect the template field names"; stacked, reversed toolbar; "Attachment 1"; grey frame.
3. **Schedule 3-A** - "TREASURY/IRS AND OMB USE ONLY DRAFT" watermark; caution icon printed over "Part I"; overflows at 1366.
4. **Schedule K-1 (Form 1120-S)** (statement; same for 1041, 1065) - three-row toolbar, form starts 68% down the first window, form drawn small, "§469" and "Form 7203" questions in a fourth style, odd Save.
5. **Schedule 1** (same head on Schedules 2, 3) - no title and no text at all: two buttons and a page; stray checkboxes.
6. **Form 8949** - no title; "prints when the return needs detailed capital-transaction reporting (Schedule D feeders)"; text runs off the page.
7. **Form 1116** - titled "Form 1116 – Foreign Tax Credit (Unknown)"; "No Form 1116 data"; placeholder row.
8. **Form 1099-MISC / 1099-NEC / 1099-K** (statements) - red checkbox label about tips jammed 12 px above Save.
9. **Schedule 8812** - no title, grey frame, serif right-aligned values unlike every other form, sideways scroll at 1366.
10. **Form 1042-S** (statement) - three-row toolbar, the one title with zero margins, number-only name "Form 1042-S".
Runner-up: **Form 3800** - 11 pages, 8,303 px, no page navigation, toolbar only at the top.

## Top 10 issues

1. **VW-15 / VW-16** Nine different page heads over 113 return forms; Form 1040 is unlike all the others and has no title.
2. **VW-17** "Show all fields" on 113 of 113 forms, amber on Form 1040, and one screen tells users to press it.
3. **VW-21** A form that is not on the return: 10 wordings, 2 styles, and 71 forms that say nothing - each still followed by a blank form and a primary "Save as PDF".
4. **VW-1** Statement Entry bar wraps into 1, 2 or 3 rows by form name; Upload is top-right on 13 screens and top-left on 38; at 1366 about 46 of 51 wrap.
5. **VW-2** Upload - the time-saver - is a pale outlined button at 2.5:1 contrast outside the card; no instruction mentions it.
6. **VW-14** Tax Return sidebar: 113 bare numbers in text order (Form 1040 4th), 28 "(E2E)/(spouse)" rows with no spouse, placeholder rows.
7. **VW-12** Select statements: 51 form numbers in 3 columns over 2.5 windows, no search, territory W-2s before 1099-NEC, mortgage and tuition forms under "Other".
8. **VW-7** App-added questions under 9 statements in three styles: red checkbox labels, browser-default boxes, and K-1 cards with their own Save.
9. **VW-20 / VW-4** Titles: 15 return forms with none, 11 + 5 with a bare number, three dash styles, owner shown four ways or not at all (14 duplicate screens indistinguishable), "(Unknown)".
10. **VW-19 / VW-6 / VW-27** The paper itself is presented inconsistently: two page scales (816 / 918), three statement alignments with blank space on the right of 26, three value typefaces.

## What I did not look at

- Spouse-tab captures (`screens/spouse/`), personal input screens, Get started screens other than Select statements, dialogs other
  than the statement delete confirmation - other reviewers' areas.
- Return forms and statements with real data, several copies, the copy switcher, upload / extraction states, save messages, the PDF
  that "Save as PDF" produces, hover and focus states: none are in the captures (VW-25).
- 1366 and 1920 screenshots exist only for Form W-2 and Form 1040 in my area; other 1366 statements are from `data/overflow_1366.csv`
  and arithmetic (said so in VW-1).
- Dependent statement captures were compared to the family-head ones by size and by viewing three samples plus the picker, not each
  of the 51 individually; the dependent picker was seen at the top only.
- Inside the forms I looked for visible breakage only at thumbnail scale on all pages, and at full size on the first 650 px of
  every screen plus the tiles named above; a box-by-box check of 113 forms was out of scope.
- Line references to source files are from the code reviewers' findings; I re-checked only `shell/shell.component.ts:672-673, 1221-1222`.
