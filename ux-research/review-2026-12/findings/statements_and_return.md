# Statements and Tax Return: everything around the two frozen kinds of screen

Reviewer area: the UI *around* statement screens and tax-return previews (finding, adding, upload, toolbars, navigation, print, wrappers). The layout of the forms themselves is not reviewed.

**Method.** Source only (no browser, no build). `screens/` and `data/` were empty when I worked, so nothing here was seen live; every finding is "from code, not seen live". Counts come from grep/scripts over `C:/us-tax/us-tax-ui/src/app` and `C:/us-tax/us-tax-ui/public/irs`. Paths below are relative to `us-tax-ui/src/app` unless they start with `us-tax-be`.

**Numbers used throughout**

| What | Count | Where |
|---|---|---|
| Statement types offered in the picker | 51 (not 56), in 5 groups | `service/statement-selection.service.ts:35-87` |
| Statement screens using the shared statement directive | 50 + 1 generic (`form-capital-statement`, Form 2439) | `forms/form-*.component.ts` |
| Tax-return preview components | 106 | `forms/form-tax-return-*.component.ts` |
| ...using the shared preview wrapper | 60 | `components/pure-pdf-preview.component.ts` |
| ...with their own copy of the toolbar | 45 (41 own templates + 2 shared templates used by 4) | see SR-22 |
| ...with no toolbar, own "Print" | 1 (Form 8862 statement) | `forms/form-tax-return-8862-statement.component.ts:34` |
| Rows in the Tax Return section, joint return, nothing entered | 113 | `shell/shell.component.ts:1752-2252` |
| Sidebar gates switched off (`if (true /* real gate */)`) | 106 | same |

---

## A. Statements journey

### SR-1 The picker names statements by form number and IRS title only
Screen(s): `statements-select` - `forms/form-statements-select.component.ts:16-33`; list `service/statement-selection.service.ts:35-87` | Kind: Language / UX | Severity: High

What the user sees: "Select statements" / "Choose which statement forms you want to work with. Only selected forms appear in the Statements list." then 51 tick boxes in a 3-column grid, each "Form 1099-INT" with a grey line "Interest Income". Other examples: "Form 1099-OID - Original Issue Discount", "Form 1099-CAP - Changes in Corporate Control", "Form 3922 - Transfer of Stock Acquired Through an Employee Stock Purchase Plan Under Section 423(c)", "Form 5498-QA", "Form 1097-BTC - Bond Tax Credit".

Why it hurts: the grey line is the IRS's own title, not an explanation. A filer who "got a letter from the bank" cannot match it to "1099-INT". There is no search box, no "who sends this" line (bank, employer, broker, university, Social Security), no "what it looks like" picture, no "most people have these" shortlist, and nothing says which ones are rare. 44 of 51 types are ones most filers will never receive, shown with the same weight as W-2.

Suggested direction: lead with plain words and the sender ("Interest from a bank - Form 1099-INT"), add a search box that matches plain words and numbers, show a "Common" group first (W-2, 1099-INT, 1099-DIV, 1099-R, SSA-1099, 1098, 1098-T, 1095-A, 1099-G, 1099-NEC) and put the rest behind "Show all". A thumbnail of the paper form on hover or in help would answer "what does it look like" (page images already exist for 9 forms in `public/irs/*_page_0N.png`).

Shared by: 1 screen, 51 items.

### SR-2 Group names do not match what is inside them
Screen(s): `statements-select` - `service/statement-selection.service.ts:35-87` | Kind: Language / UX | Severity: Medium

What the user sees: 5 headings - "Employment & compensation" (10), "Investment & capital" (13), "Pass-through, estate & trust" (4), "Retirement & government benefits" (12), "Other" (12).

Why it hurts: "Other" holds some of the most common statements: Form 1098 (mortgage interest), 1098-T (tuition), 1098-E (student loan), 1095-A (health marketplace). "Employment & compensation" holds unemployment (1099-G) and gambling winnings (W-2G). "Retirement & government benefits" holds education-savings and ABLE-account forms (1099-Q, 1099-QA, 5498-ESA). "Investment & capital" holds cancelled debt (1099-C) and repossession (1099-A). "Pass-through" is tax jargon.

Suggested direction: group by life area in plain words - Work, Bank and investments, Retirement and Social Security, Home and loans, Education, Health insurance, Business and partnerships, Other.

Shared by: 1 screen.

### SR-3 Once one person has saved a statement type, the other person cannot add theirs from their own tab
Screen(s): sidebar Statements section, Spouse and dependent tabs - `shell/shell.component.ts:2725-2731` (`statementFormBelongsHere`), `:1424-1435`; picker `forms/form-statements-select.component.ts:126-166` | Kind: UX | Severity: High (from code, not seen live - please confirm on the live app first)

What the user sees: the statement choice is one list for the whole household (`/api/statement-selection`), but a type is listed on a tab only when no entry has an SSN yet or one entry carries that tab's SSN. Example: the Family Head saves his W-2. On the Spouse tab "Form W-2" is now missing from Statements, while Select statements shows Form W-2 already ticked. The only action on that tick is to un-tick it, which asks "Remove Form W-2 - Wage and Tax Statement? This will delete its saved entries and cannot be undone." and deletes the Family Head's W-2 (`deleteAllEntries(formId)` is per type, not per person).

Why it hurts: the spouse has no visible route to add her own W-2. The only working route is hidden: go to the Family Head tab, "Add another", and type the spouse's SSN into the form. Nothing tells the user this.

Suggested direction: on each tab always list every chosen type, and let that tab's "Add" create an entry for that person. Keep the ownership rule for which entries show, not for whether the type shows.

Shared by: every statement type, on Spouse and each dependent tab.

### SR-4 Whose statement it is depends on an SSN typed inside the form; nothing shows the owner
Screen(s): all 51 statement screens - `service/statement-entry-state.service.ts:31-42`, `service/statement-data.service.ts:96-116` | Kind: UX / Trust | Severity: High

What the user sees: no owner control anywhere. A new entry is pre-filled with the active tab's SSN in the recipient box; the return assigns the statement by that box. After saving without it a dialog says "The SSN is missing".

Why it hurts: the owner is an invisible side effect of a box most people will not think about. An uploaded statement overwrites the SSN box with what was read (a misread digit silently moves or orphans the statement). The screen never says "This is Maria's W-2".

Suggested direction: show the owner as a plain line or selector in the wrapper above the form ("This statement belongs to: Maria"), driven by the same field, and warn when the SSN read from an upload does not match anyone in the household.

Shared by: 51 screens.

### SR-5 "Entry" list: copies are numbered, not named, and mix the whole household
Screen(s): all statement screens - `components/statement-entry-toolbar.component.ts:22-34, 160-170`; backend `us-tax-be/.../StatementResource.java:40-56` (list is per user, not per person) | Kind: UX / Language | Severity: High

What the user sees: a drop-down labelled "Entry" whose options read "Form W-2 - Wage and Tax Statement #1", "... #2", "... #3". On the Family Head tab the list includes the spouse's and dependents' W-2s too (the list endpoint returns every entry of that type for the account).

Why it hurts: with three W-2s nobody knows which "#2" is. The user must open each to find the employer. "Entry" is a database word. The long repeated label hides the only part that differs.

Suggested direction: label each copy by what the user recognises - payer/employer name, owner first name, and the main amount ("Acme Corp - Maria - $52,300"); call the control "Your W-2s" or show the copies as a short list or tabs; show only the active person's copies (or group by person).

Shared by: 51 screens.

### SR-6 Deleting the last copy removes the statement type and moves the user to another screen
Screen(s): all statement screens - `components/statement-entry-toolbar.component.ts:133-149` | Kind: UX | Severity: Medium

What the user sees: "Delete" asks "Delete the selected Form W-2 - Wage and Tax Statement entry? This will remove its data and cannot be undone." If it was the only copy, the type is also un-selected for the whole household and the user lands on "Select statements" with no message.

Why it hurts: a user who wanted to clear a wrongly typed W-2 and start again loses the screen and has to find and tick W-2 again. The confirm text does not warn about that.

Suggested direction: after deleting the last copy stay on the screen with a blank form (or an empty state with "Add a W-2"); say in the confirm what will happen.

Shared by: 51 screens.

### SR-7 Opening a statement screen creates an empty copy without the user asking
Screen(s): all statement screens - `service/statement-entry-state.service.ts:56-72` (`ensureEntries(..., true)`) | Kind: UX | Severity: Medium

What the user sees: a visit to "Form 1099-INT" makes an "#1" entry on the server. "Add another" makes another blank one each time. Blank copies stay in the Entry list.

Why it hurts: the list can hold blanks the user never filled ("#2" empty). There is no empty state that explains what to do ("You have not added a 1099-INT yet - upload a photo or type it in"). The checklist correctly ignores blank ones, but the Entry list does not.

Suggested direction: an explicit empty state with two actions (Upload / Type it in); create the record on first save; hide or prune never-saved blanks.

Shared by: 51 screens.

### SR-8 Upload: one small button, no guidance, and it overwrites the open copy
Screen(s): all statement screens - `shell/shell.component.ts:391-401, 1522-1541`; `directives/statement-form.directive.ts:114-135` | Kind: UX | Severity: High

What the user sees: an outlined button "Upload statement" at the far right of the Entry bar; while working it reads "Extracting...". Accepted: .pdf .jpg .jpeg .png .tiff .tif .bmp (10 MB limit enforced by the backend, not stated on screen). No drag-and-drop area, no hint about photo quality, no multi-file upload.

Why it hurts:
- The values read are written into the copy that is open. If that copy already holds a saved statement, its boxes are replaced with no question. The natural expectation ("upload my second W-2") destroys the first unless the user pressed "Add another" first.
- iPhone photos are HEIC by default and are refused by the file filter.
- One file at a time, one type at a time: a user with 6 documents must know each one's form number first, tick it, open it, then upload. The app cannot be handed a pile of documents and work out what they are.
- "Extracting" is a technical word; the limit and accepted formats are not shown.

Suggested direction: a clear upload area ("Add a photo or PDF of this form, or type it in"), always create a new copy from an upload when the open copy has data (or ask), accept HEIC, state the size limit. Longer term: one "Upload your tax documents" place that recognises the type.

Shared by: 51 screens (button is in the shell, one copy).

### SR-9 After upload nothing shows which boxes were read or how sure the reading is
Screen(s): all statement screens - banner text in each `forms/form-*.component.ts` (e.g. `forms/form-1099-int.component.ts:22`); backend `us-tax-be/.../DocumentExtractionResource.java:96-152` returns values only | Kind: UX / Trust | Severity: High

What the user sees: an amber banner, then the form with values in it. The Save button becomes "Verify & Save". No box is highlighted, no "check this one" mark, no count ("we filled 14 boxes"), and the original document is not shown beside the form.

Why it hurts: the user is asked to "review all fields" on a dense IRS layout without knowing which boxes the machine filled, which it left empty because they were empty, and which it could not read. The reading service does return a confidence per field (it is discussed in `GenericFieldMapper.java`), but it is dropped before the screen. Checking against the paper means holding the paper next to the monitor.

Suggested direction: mark filled boxes (light tint until saved), flag low-confidence ones, show a short summary line ("Filled 14 boxes - 2 need a look"), and show the uploaded image beside or above the form during review.

Shared by: 51 screens.

### SR-10 Three wordings of the same "check what was read" banner
Screen(s): 50 statement screens | Kind: Consistency / Language | Severity: Low

What the user sees:
- 27 screens: "Data was auto-extracted. Review before saving."
- 22 screens: "Data was auto-extracted from your uploaded document. Please review all fields for accuracy before saving."
- 1 screen: "Data was auto-extracted. Review each field before saving."

Why it hurts: same event, three texts; "auto-extracted" is not a plain word.

Suggested direction: one shared banner: "We read this from your document. Please check each box, then save."

Shared by: 50 screens (the banner and its CSS are pasted into each; the CSS exists in 50 copies).

### SR-11 Upload errors can be technical
Screen(s): all statement screens - `shell/shell.component.ts:1535-1538`; backend `DocumentExtractionResource.java:60-83, 160-168` | Kind: Language | Severity: Medium

What the user sees: a dialog "Could not read the document" with the backend's text when present, for example "Document extraction is not supported for form type: 1098-vli", "Document extraction service is not configured.", "File exceeds maximum size of 10 MB.", "Document extraction service encountered an error. Please try again or enter data manually."; fallback "Failed to extract document. Please try again or enter data manually."

Why it hurts: the Upload button is shown on every statement type, including types the reader does not support; the user finds out only after choosing a file, in developer wording with an internal id ("1098-vli").

Suggested direction: hide or disable Upload where it is not supported (with "This form has to be typed in"); rewrite all messages in plain words with a next step.

Shared by: all statement screens; I did not count how many types the reader supports.

### SR-12 Nothing tells the user that a saved statement has reached the return
Screen(s): all statement screens; checklist `forms/form-your-checklist.component.ts:106-131` | Kind: UX / Trust | Severity: High

What the user sees: after Save: "Saved successfully" for 3 seconds. Nothing else. The only later evidence is (a) "Your checklist" under Get started: "Statements to enter - 2 of 3 entered", each row "1 entered" / "Not started", and (b) a blue note on return forms "Inputs have changed since the last computation. Click "Compute return" in the header to refresh."

Why it hurts: the user cannot see "your W-2 wages of $52,300 are on Form 1040 line 1a". Many statements also need a matching input screen before they count (the checklist row shows "For: ..." but the statement screen does not), so a saved statement can silently do nothing until another screen is answered.

Suggested direction: after save show where it goes ("Saved. This adds $52,300 to your wages. Next: Employment questions"), and after compute show per statement whether it was used and on which line.

Shared by: 51 screens.

### SR-13 Sidebar shows the statement title twice
Screen(s): sidebar Statements - `service/statement-selection.service.ts:160-168, 229-235` (label becomes "label - description") with `shell/shell.component.ts:1429-1434` and `:870-871` (description rendered again) | Kind: UI | Severity: Low

What the user sees (from code): "Form 1099-INT - Interest Income" and under it, small grey, "Interest Income" again. Long ones wrap in the 320 px sidebar: "Form 1099-R - Distributions from Pensions, Annuities, Retirement" plus the same text below.

Suggested direction: one line: plain name first, form number small.

Shared by: every chosen statement.

### SR-14 Statement screens: Save feedback and failures
Screen(s): 50 statement screens - e.g. `forms/form-1099-int.component.ts:311-316`; `directives/statement-form.directive.ts:95-112, 196-200` | Kind: UX / Consistency | Severity: Medium

What the user sees: "Saved successfully" (disappears after 3 s) or "Save failed" with no reason and no next step. A copy that fails to load shows nothing at all (the error goes to the browser console only), leaving a blank form that looks like an empty statement. Removing a type in the picker that fails on the server just re-ticks the box silently (`forms/form-statements-select.component.ts:147-154`).

Why it hurts: "Save failed" leaves the user stuck; a silent load failure invites re-typing and overwriting good data. Personal input screens say "Saved" (`utils/saved-status.ts:18`), statement screens say "Saved successfully" - two wordings for one event.

Suggested direction: one shared save-status line for all screens; on failure say what to do; on load failure show a clear message and block Save.

Shared by: 50 screens (36 with a plain field + 14 with a signal; same texts).

### SR-15 Instructions above the form: 14 different wordings, some with developer language
Screen(s): 50 statement screens (`<p class="instructions">`) | Kind: Language / Consistency | Severity: Medium

What the user sees: 28 screens: "Enter the information exactly as it appears on your Form X." The other 22 add various tails: "; the app will normalize formats." / "the app will normalize formats (e.g., "$1,234.56", "USD 1234.56", "(1,234.56)")" / "If a box is blank on your 1099-B, you may leave it blank here." RRB-1099 and RRB-1099-R add tax rules ("Box 5 (Net SSEB) equals Box 3 minus Box 4 and may be negative; use Box 5 (not Box 3) in IRS Pub. 915 worksheets..."). Form 1095-C has a 5-sentence paragraph. W-2GU/VI/AS say "If a box is blank on your W-2" (wrong form name).

Why it hurts: "normalize formats" means nothing to a filer; upload is not mentioned in any of them although it is the faster path.

Suggested direction: one shared sentence: "Upload a photo or PDF of your Form X, or type the boxes as printed. Leave a box empty if it is empty on your form." Move form-specific rules into help.

Shared by: 50 screens.

---

## B. Tax Return section today, and the owner's four requirements

### SR-16 The section lists 113 forms for every return, open by default
Screen(s): sidebar "Tax Return" - `shell/shell.component.ts:1752-2252` (106 gates as `if (true /* real gate */)`), `:904-913` (section left expanded on purpose), `:1193-1199` | Kind: UX | Severity: High

What the user sees on a joint return's Family Head tab with nothing entered: 113 rows, all with the same PDF icon. They include all four main returns at once ("Form 1040", "Form 1040-NR", "Form 1040-SR", "Form 1040-SS"), 28 owner pairs such as "Form 8606 (you)" / "Form 8606 (spouse)" (14 forms x 2 - also shown to a single filer who has no spouse, because the owner filter only applies to separate returns, `:1266-1293`), and placeholder rows for forms that do not exist yet ("Form 4852 (you)", "Form 4852 (spouse)", "Form 1116", `:1978-2005, 2210-2214`). Only 3 rows are gated today: Schedule F, Schedule J, "Form 8862 statement". The section is expanded at sign-in, so the Statements/Incomes/Deductions sections sit above a list about 4,000 px tall.

Why it hurts: a filer with one W-2 sees Form 7207 (advanced manufacturing credit) and Form 8933 (carbon oxide sequestration) as part of "their" return. The real return (usually 1 to 4 forms) is lost.

Suggested direction: see SR-17 to SR-20.

Shared by: every tab that has a return.

### SR-17 Requirement 1 - "only forms that are part of this return": there is no single reliable signal today
Screen(s): `shell/shell.component.ts:1791-2252`; backend `us-tax-be/src/main/java/com/ustax/microservices/TaxReturnComputation.java:56-213`, `model/output/AttachedForms.java`, `model/output/RequiredAttachmentForm.java` | Kind: UX (analysis) | Severity: High

What exists: the `GET /api/tax-return` body is one record with about 150 parts. "Is this form on the return" is expressed in four different ways, and the sidebar's switched-off gates (kept as comments) mirror them:

| Shape of the signal | Gates | Reliable? |
|---|---|---|
| Top-level object is null or not (`computation?.form2441`, `scheduleB`, `form6251` ...) | 52 | Not always. Some objects are built whenever there is any related input, not when the IRS requires the form (Schedule B below the $1,500 line, Form 6251 with no AMT, Form 8582). |
| `attachedForms.<x>List` has copies | 28 | Best of the four: a copy is added only when the form is produced. Per-owner forms need "has a taxpayer copy / has a spouse copy". |
| Top-level list (`form8814List`, `form1116List`, `form5695List` ...) | 6 | Good. |
| A helper that looks for non-zero lines (`hasSchedule1Data`, `hasSchedule2Data`, `hasSchedule3Data`, `hasScheduleAData`, `:1642-1690`) or one line (`form8880.line12 != null`) | 6 | These exist because the object is always present; the rule lives in the UI. |
| No gate at all - comment says "display-only preview" or "self-employment supporting form (blank until SE compute phases)" | 12 | Forms 8960, 4835, 7206, 8829, 4562, 8283, 8938, 8990, 8828, 8379, 8611, 2210-F. Several comments are stale (CLAUDE.md says these are computed now). |
| Other (Form 172 via `form1040.form172`, Form 982) | 2 | - |

Other facts that matter:
- `RequiredAttachmentForm` already has `required` and `requirementReason` (11 parts use it: Forms 4797, 4684, 2106, 3903, 8853, 8889, Schedule E ...). That is the right idea, but only for those.
- The four main returns have no gate: nothing in the sidebar decides 1040 vs 1040-SR vs 1040-NR vs 1040-SS.
- The gates read `taxReturnService.computation()` (the household return, `:1791`), while every preview reads `tabComputation()` (the tab's own return, `service/tax-return.service.ts:196-209`). Restored as written, the Spouse tab on separate returns and a dependent's own return would list forms from the wrong return.
- Form 4868 (extension) is not part of the return at all; it is filed separately and earlier.
- Restoring gates also means un-skipping 9 e2e assertions (`:1800-1803`).

Suggested direction: do not restore 106 hand-written tests in the UI. Have the backend return one list per return - `formsInReturn: [{ formId, title, plainName, sequenceNo, copies: [{label, ownerRole}], reason }]` - built where the return is assembled (the e-file inventory work already needs exactly this list). The sidebar then renders that list and nothing else; "why is this form here" can use `reason`. Until the backend list exists, a UI-side stopgap is possible: gate on the commented expressions, switch to `tabComputation()`, and treat the 12 ungated forms as hidden unless their `attachedForms` list or object has data.

Shared by: 113 rows.

### SR-18 Requirement 2 - order: today alphabetical, Form 1040 is fourth and schedules are last
Screen(s): `shell/shell.component.ts:1452, 1456-1468` (`sortByLabel`, numeric collator) | Kind: UX | Severity: High

What the user sees today: "Form 172", "Form 461", "Form 982", "Form 1040", "Form 1040-NR", "Form 1040-SR", "Form 1040-SS", "Form 1062", "Form 1116 ...", ... "Form 8995-A", then "Schedule 1", "Schedule 1-A", "Schedule 2", "Schedule 3", "Schedule 3-A", "Schedule 8812", "Schedule A", "Schedule A (Form 1062)", "Schedule A (Form 4136)", "Schedule A (Form 8911)", "Schedule A (Form 8936)", "Schedule B" ... "Schedule SE". Form 1040 is row 4; Schedule 1 is about row 86. "Schedule A (Form 8936)" (a sub-schedule of Form 8936) sits between Schedule A and Schedule B although it belongs to a form that is not even listed by that number.

Two candidate orders for "then other forms":

IRS Attachment Sequence No. is printed on each form; the IRS asks paper filers to put schedules and forms behind Form 1040 in that order. There is no table of it anywhere in the code (UI or backend). I read it from the layout files in `public/irs/*_elements.json` (script, page 1 text; verify before use):

| Form | Seq | Form | Seq | Form | Seq |
|---|---|---|---|---|---|
| Schedule 1 | 01 | Form 4137 | 24 | Form 8889 | 52 |
| Schedule 1-A | 1A | Form 4684 | 26 | Form 8880 | 54 |
| Schedule 2 | 02 | Form 4797 | 27 | Form 8995 | 55 |
| Schedule 3 | 03 | Form 4972 | 28 | Form 8995-A | 55A |
| Schedule 3-A | 3A | Form 5329 | 29 | Form 8888 | 56 |
| Form 4852 | 04 | Form 6198 | 31 | Form 8919 | 61 |
| Form 2210 | 06 | Form 6251 | 32 | Form 8958 | 63 |
| Form 2210-F | 06A | Form 8615 | 33 | Form 461 | 64 |
| Schedule A | 07 | Form 2555 | 34 | Form 8941 | 65 |
| Schedule B | 08 | Form 8283 | 36 (asset; IRS form usually shows 155 - check) | Form 6252 | 67 |
| Schedule C | 09 | Form 4835 | 37 | Sch A (8936) | 69A |
| Schedule D | 12 | Form 8839 | 38 | Form 8959 | 71 |
| Form 8949 | 12A | Form 8853 | 39 | Form 8960 | 72 |
| Schedule E | 13 | Form 8814 | 40 | Form 8962 | 73 |
| Schedule F | 14 | Schedule EIC | 43 | Form 5695 | 75 |
| Schedule R | 16 | Schedule H | 44 | Form 4136 | 79 |
| Schedule SE | 17 | Schedule 8812 | 47 | Form 6781 | 82 |
| Form 1116 | 19 | Form 8606 | 48 | Form 982 | 94 |
| Schedule J | 20 | Form 8863 | 50 | Form 8824 | 109 |
| Form 2441 | 21 | Form 4952 | 51 | Form 2106 | 129 |
| Form 3800 | 22 | | | Form 8396 | 138 |

Remaining with a number: 8881 (130), 8911 (151), Sch A 8911 (151A), 8912 (154), 8933 (165), 8815 (167), 5074 (168), 3903 (170), 8829 (176), 4562 (179), 7206 (206), 7207 (207), 7210 (210), 4563 (563), 6765 (676), 8801 (801), 8834 (834), 8582 (858), 8862 (862), 8689 (869), 8938 (938), 8990 (990), 8379 (104), 8611 (90), 8826 (86), 8844 (99), 1062 (106), Sch A 1062 (106A), 8859 (106), 8828 (64). No number found on: Forms 172, 4547, 4868, 8833, Schedule A (Form 4136), and the 1040 family.

Comparison:
- Sequence order is what the IRS expects in an assembled return, and it interleaves schedules and forms (Form 4852 and Form 2210 come before Schedule A; Schedule R, SE come after Form 8949). For a reader looking for "Schedule C" or "Form 8889" it looks random, and several forms have no number.
- "1040, then schedules, then forms by number" is the owner's wording and is what a person scanning a list expects: you look a form up by its name.

Recommendation: use two orders for two jobs.
1. On screen (sidebar list): Form 1040 (the one main return that applies) -> numbered schedules 1, 1-A, 2, 3, 3-A -> lettered schedules A, B, C, D, E, EIC, F, H, J, R, SE, 8812 -> other forms in number order (172, 461, 982, 1116, 2106 ...). A sub-schedule goes directly under its parent form ("Form 8936" then "Schedule A (Form 8936)"; "Form 8949" may sit under Schedule D). This needs an explicit sort key per form, not a label sort.
2. In the combined PDF / zip (SR-21): IRS Attachment Sequence order behind Form 1040, because that file is what gets printed and mailed. Forms without a number go last; Form 4868 is left out.
Store `sequenceNo` once (backend list in SR-17) so both orders come from one table.

Shared by: the whole section.

### SR-19 Requirement 3 - "Show all fields" must not show in production
Screen(s): 60 previews via `components/pure-pdf-preview.component.ts:55-58`, plus 43 pasted copies of the same button in 41 `form-tax-return-*.component.html/.ts` files and 2 shared templates (`form-tax-return-4137.shared.html:26`, `form-tax-return-8919.shared.html:26`) | Kind: UX / Trust | Severity: High

What the user sees: on 105 of 106 return forms, next to "Save as PDF", a grey button "Show all fields" (hover text "Show field names inside every input"). Pressing it turns every box amber and fills it with internal names such as `f1_14_0`, `filing_status_married_filing_jointly`; the button becomes "Hide all fields".

Where it is defined: one shared definition (60 forms) + 43 pasted template copies; each of those 41 + 4 components also has its own `debugMode` signal, `toggleDebug()` and CSS (`.debug-btn`, `.show-debug`). There is no flag for it: `environments/environment.ts` / `environment.prod.ts` hold only `production`, `apiBaseUrl`, `buildDate`, and `environment.production` is used in only 3 places (phone sign-up, a guard, auth).

What hiding needs:
- The quick way: one global CSS rule that hides `.toolbar-button.debug-btn` when a class on `<body>` says "production" (set once from `environment.production`). One place, no edits to 44 templates, button still in the page source.
- The clean way: add `showDebugTools` to the environment files (true in dev, false in prod; optionally also true for the support role via `RoleService`) and wrap the button in the shared component; move the 43 copies to the shared toolbar (SR-22) so there is one button to guard.
- Texts that mention the button must go too: "Use "Show all fields" to inspect the template field names." (`forms/form-tax-return-8911sa.component.html:16`).
- A build-time flag is safer than a runtime switch: with `environment.production` the dev tool cannot be turned on by a user.

Shared by: 105 previews.

### SR-20 Requirement 4 - "download all forms": what exists, and what a zip or one PDF would take
Screen(s): all previews - `utils/form-pdf.ts` (`saveFormPdf`, `showPdf`, `pdfFileName`), `utils/print-tax-form.ts`, `utils/continuation-statement.ts` | Kind: UX (analysis) | Severity: High (missing feature)

What exists today:
- There is no "Print" button. Every preview has "Save as PDF" (105 forms); only "Form 8862 statement" has "Print". The owner's brief says "each return form has Print" - the label and behaviour differ from that.
- "Save as PDF" fills the IRS PDF template in the browser with pdf-lib (already a dependency; no zip library is installed) and opens it in a new browser tab (owner decision 2026-12-03); the file is downloaded only if the tab is blocked. The user then saves or prints from the browser's PDF viewer.
- Templates: `public/irs/` holds 139 `*_semantic_labels.pdf`, 101 `*_elements.json`, 133 CSV maps (75 MB). Every listed form has a template. Exceptions: Form 1040-X (no template, falls back to printing the page - but it is not listed), and the Form 8862 statement (an HTML page, browser print only).
- Two implementations: 60 shared-wrapper forms + 10 others call `saveFormPdf`; 33 components carry their own pdf-lib code ending in `showPdf(...)`. Both end by *showing* the file; neither returns the bytes.
- Multi-copy forms already merge copies into one PDF (`saveFormPdf` copies loop) and can append continuation pages.

Feasibility:
- All 105 forms can produce PDF bytes in the browser, so a zip or a combined PDF is feasible without the backend. Work needed: (1) split "build bytes" from "show" in `saveFormPdf` and in the 33 own exporters (or move those 33 onto `saveFormPdf`); (2) a registry "form id -> build function" that works without the preview being on screen (today the values live inside each preview component, which only exists while its sidebar row is selected - this is the main cost); (3) the list of forms in this return (SR-17); (4) a zip library (fflate or JSZip, small) or none for the single PDF.
- A single combined PDF is cheaper and better for most users: pdf-lib `copyPages` is already used, no new library, one file to print or keep, pages in IRS sequence order. A zip is better when the user wants to hand single forms to someone.
- A backend alternative (server fills and returns one PDF) avoids the "preview must be mounted" problem but duplicates the field mapping that now lives in 100+ UI components. Not recommended as a first step.

Recommendation: one button at the top of the Tax Return section and on Form 1040: "Download your return (PDF)" -> one file, Form 1040 first, then IRS sequence order; a second choice "Download forms separately (.zip)".

File naming today: "Form-8606-2026.pdf", "Schedule-C-2026.pdf", owner suffix in two positions ("Form-8606-Spouse-2026.pdf" in 4 places vs "Form-N-2026-Spouse.pdf" style `Form-N${TAX_YEAR}${owner}` in 1, `forms/form-tax-return-*.ts`). No taxpayer name. Suggested: combined "2026-Federal-Tax-Return-Lastname.pdf"; inside a zip a number prefix so files sort in return order: "01-Form-1040.pdf", "02-Schedule-1.pdf", "03-Schedule-B.pdf", owner as "-Maria".

What to include (needs an owner decision, see open questions): the forms filed with the return - yes. Worksheets kept for records (Forms 8582/6198 worksheets, Schedule D tax worksheet, the "Form 8862 statement") - as a separate "For your records" part. The statements the user entered (W-2, 1099) - not as IRS forms (they are the user's own typed copies, not the official ones), but a one-page list of what was entered is useful. A plain-language summary page first (SR-32). Form 4868 - never in the return file.

Shared by: the whole section.

### SR-21 Debugging-only or unfinished things a user can see today (whole app, what I found from this area)
Kind: Trust | Severity: High as a group

1. All 113 return forms listed (SR-16); Tax Return section forced open at sign-in (`shell/shell.component.ts:904-913`).
2. "Show all fields" on 105 forms (SR-19).
3. Placeholder rows for forms that do not exist: "Form 4852 (you)", "Form 4852 (spouse)", "Form 1116" (`shell/shell.component.ts:1986-1993, 2006-2013, 2210-2214`).
4. Blank IRS forms always drawn even when the form is not on the return - 15 templates carry "TEMP ... always render preview" (`form-tax-return-1040.component.html:18`, `-2441:19`, `-4137.shared:17`, `-4852:17`, `-8815:13`, `-8919.shared:17`, `-8949:13`, `-8995:19`, `-schedule-1a:19`, `-schedule-c:20`, `-schedule1:13`, `-schedule2:13`, `-schedule3:13`, `-schedulea:13`, `-scheduleb:13`); the 60 shared-wrapper forms always draw a blank form with no message (SR-33).
5. Texts written for developers: "The blank IRS template below shows the form layout for reference." (Schedule C, Form 8949); "Use "Show all fields" to inspect the template field names." (Schedule A (Form 8911)); "Loading Form 1040 template…"; "Failed to load <title> layout: <browser error text>"; "PDF export failed: <error text>" (`components/pure-pdf-preview.component.ts:186, 196`).
6. Hover text on boxes falls back to the internal field name when no caption exists (`form-tax-return-1040.component.html:56`: `field.tooltip || field.label || field.name`).
7. Two sidebar buttons that do nothing: "Profile & preferences" and "System setup" (`shell/shell.component.ts:331-340`, no click handler).
8. "Statement form unavailable / The selected statement form is not configured." (`forms/form-capital-statement.component.ts:152-153`).
9. Owner labels fall back to lower-case "you" / "spouse" in row names: "Form 8606 (you)" (`service/owner-names.service.ts:76-78`).
10. "Form 8862 statement" row and screen name (an internal continuation sheet) with a "Print" button and the text "No statement is needed: everyone fits on Form 8862 (or Form 8862 isn't on the return)."
11. Leftover template code not reachable but shipped: `components/dashboard/*widget.ts` (sales/stats widgets), `form-tax-return-1040x` (unlisted), a `.bak-pre-rename` file in `forms/`.
Other reviewers cover input screens; I did not search those for debug features.

---

## C. Around a return form

### SR-22 Not one toolbar but 46 copies of it
Screen(s): all previews | Kind: Consistency | Severity: Medium

Counts: toolbar markup - 1 shared (60 forms) + 43 pasted copies; toolbar CSS (`.toolbar-button`, `.preview-toolbar`) defined in 46 files (values are the same today: #3538cd, 0.45rem 0.85rem, 0.85rem); PDF export - 33 own implementations + 1 shared function; `debugMode` logic - 45 copies.

Why it hurts: any change the owner asked for (hide Show all fields, add "Download all", rename "Save as PDF" to "Print / Save") must be made in up to 46 places, and one missed copy is an inconsistency the user sees.

Suggested direction: one "return form frame" component (title, notes, copy switch, actions) that all 106 previews use; the frozen form body goes inside it.

Shared by: 106 previews.

### SR-23 Titles: five styles, and 20 forms have no title at all
Screen(s): previews | Kind: Consistency / UI | Severity: Medium

Counts (106 components):
- 60 via shared wrapper, full title with a long dash: "Form 3903 — Moving Expenses".
- 26 own `<h3>`: long dash 11 ("Form 4952 — Investment Interest Expense Deduction"); short dash 7 ("Form 6251 – Alternative Minimum Tax", "Schedule D – Capital Gains and Losses", Forms 1116, 8801, 8814, 8995, Schedule 1-A); hyphen 2 ("Form 5695 - Carryforward of Residential Energy Credit", "Schedule A (Form 8936) - Clean Vehicle Credit Amount"); number only 5 ("Form 2441", "Form 8839", "Form 4137 (name)", "Form 8919 (name)", "Form 4852 #1 (name)"); 2 computed.
- 20 with no heading: Form 1040, Schedules 1, 2, 3, A, B, C, 8812, Forms 2210, 8815, 8888, 8889, 8949, 8962, 8995-A, 4137 x2, 8919 x2, 8862 statement (`forms/form-tax-return-1040.component.html:1-20` etc.).
- Wrong or shortened names: "Form 5695 - Carryforward of Residential Energy Credit" (the form is "Residential Energy Credits"); "Schedule R — Elderly/Disabled Credit".
- Owner shown three ways: "(You)" / "(Spouse)" (Form 4972), first name (4137, 8919, 4852), buttons "You" / "Spouse" (Form 8889).

Why it hurts: the most important screens (1040, Schedules 1-3, A, B) open with no heading; the sidebar row is the only name, and it is a bare number.

Suggested direction: one title line for all: plain name first, IRS name second ("Capital gains and losses - Schedule D"), owner as the person's first name.

Shared by: 106 previews.

### SR-24 Sidebar rows are bare numbers
Screen(s): sidebar Tax Return - `shell/shell.component.ts:1193-1199, 1808-2245` | Kind: Language | Severity: High

What the user sees: "Form 8995", "Form 6251", "Form 8960", "Schedule 2". No words. (Input screens do carry words: "Home energy credits (Form 5695)".)

Why it hurts: the brief says users will not remember form numbers. After filtering to the forms in the return (SR-17) the list is short enough to afford a description on each row.

Suggested direction: "Schedule B - Interest and dividends", "Form 8995 - Business income deduction"; the same plain name as the matching input screen so the two can be linked.

Shared by: 113 rows.

### SR-25 Forms with several copies: four different ways to move between them
Screen(s): previews and sidebar | Kind: Consistency / UX | Severity: Medium

1. One sidebar row per copy: Form 4852 ("Form 4852 #2 (name)"), Form 1116 ("Form 1116 (category)").
2. One sidebar row per owner: 14 forms (8606, 4972, 8919, 4137, Schedule H, 8881, 6765, 8941, 8826, 8844, Schedule SE, 4852, 2555, 4563), plus Form 5329 which gets a second row only when the spouse has one.
3. Buttons above the form (`copy-switch-btn`, 20 forms; its CSS is pasted in 20 files). The word before the buttons varies: "Copy:" 8, "Facility:" 3, "Person:" 2, "Activity:", "Business:", "Casualty:", "Exchange:", "Farm:", "Position:", "Sale:" 1 each. Form 8889 uses buttons "You" / "Spouse" where other per-person forms use sidebar rows. Form 8814 has its own "Child:" selector (`child-selector`), Form 4972 its own "Participant's distribution:" with a button called "First" (`form-tax-return-4972.component.html:13-18`), Form 8606 "Own IRAs" / "Inherited IRA 1".
4. All copies stacked as extra pages in one preview (Schedule E, Form 8863 and others via `extraCopies`).
Form 4972 and Form 8606 use both 2 and 3 at once.

Why it hurts: the user cannot learn one habit; "Copy:" says nothing about what differs.

Suggested direction: one pattern - one sidebar row per form, with one shared copy switch in the frame labelled by what the copy is ("Maria's", "Rental at 12 Oak St").

Shared by: about 40 previews.

### SR-26 "Where did this number come from" - no tracing
Screen(s): all previews | Kind: UX / Trust | Severity: High

What the user sees: read-only boxes. Hover shows the line caption (or an internal name, SR-21 item 6). No box can be clicked; nothing links a number to the statement or answer behind it. The only cross-links in the app run the other way (checklist "Fix"/"Review" -> input form; "Back to <form>" after following a link, `shell/shell.component.ts:385-390`).

Why it hurts: the first question on seeing a surprising number ("why is line 1a $61,000?") has no answer; the user must guess which of ~200 input screens to open.

Suggested direction: start small in the frame, not in the frozen form: a "What makes up this form" panel listing the inputs that fed it (statements and screens, with links). Later: click a line to see its parts.

Shared by: 106 previews.

### SR-27 A form that is not on the return: 12 different headings, or nothing
Screen(s): previews | Kind: Consistency / Language | Severity: Medium

Counts: 38 preview templates have an empty-state block; the shared wrapper (60 forms) has none - it draws a blank IRS form with no explanation.

Headings found: "No <form> data yet" 10; "<form> is not currently required for this return" 8; "No computed return yet" 5; "No <form> data" 5; "<form> not currently required" 2; "<form> is not currently attached" 2; "No <form> output yet", "<form> not yet computed", and 4 more one-offs.

Texts found (about 30 different), with tax or developer language: "This worksheet appears when a rental loss is limited by your amount at risk under §465."; "Schedule B appears when required by interest/dividend thresholds or related trigger conditions (Internal Revenue Code §6012; IRS 2026 ... instructions)."; "Form 8949 prints when the return needs detailed capital-transaction reporting (... feeders)."; "... complete the Premium tax credit intake form"; "when AMT or PAB interest applies"; "appears when the taxpayer itemizes deductions".

Why it hurts: two different situations are mixed - "you have not computed yet" and "this form is not needed for you" - and neither is said plainly. With the list filtered (SR-17) most of these become unreachable; the one that stays is "not computed yet".

Suggested direction: two shared messages only: before compute "Your return has not been calculated yet. Choose Compute return." and (if a form can still be opened while not in the return) "You do not need this form."

Shared by: 106 previews (38 with text, 60 with none, 8 other).

### SR-28 Warnings are not connected to the return forms
Screen(s): compute dialogs `components/app.topbar.ts:254-276, 346-350`; checklist `forms/form-your-checklist.component.ts:166-190`; previews | Kind: UX | Severity: Medium

What the user sees: on Compute, a dialog with a numbered plain-text list: "We found 3 item(s) that need review before computing your return: ... Do you want to compute anyway?" ("Compute anyway" / "Review first") or "Fix these items first ... Open the form(s) named above, fix the issue, then try again." The messages have no links. The same messages with "Fix" / "Review" buttons exist only on "Your checklist" under Get started. Return forms show no warnings; if the user chose "Compute anyway", the forms look exactly like a clean return.

Why it hurts: after "Review first" the dialog closes and the list is gone; the user must know to open Get started > Your checklist. A return computed over warnings carries no mark.

Suggested direction: make the dialog items links (or send "Review first" to the checklist); show a small "2 notes on this return" line in the return frame that opens the same list.

Shared by: all previews, 2 dialogs.

### SR-29 "Inputs have changed" note, and no "calculated at" time
Screen(s): previews - `components/pure-pdf-preview.component.ts:50-51` and 40+ copies | Kind: Language / UX | Severity: Medium

What the user sees: "Inputs have changed since the last computation. Click "Compute return" in the header to refresh." The form below still shows the old numbers at full strength. The time of the last calculation is tracked (`service/tax-return.service.ts:228 lastComputedAt`) but shown nowhere.

Why it hurts: "inputs", "computation", "header" are app words; old numbers can be printed or saved as PDF while stale ("Save as PDF" is not blocked or marked).

Suggested direction: "You changed your answers after this was calculated. Calculate again to update." with the button in the note itself; grey the form or stamp the saved PDF while stale; show "Calculated today 14:05".

Shared by: all previews.

### SR-30 Print quality, from code
Screen(s): previews | Kind: UI | Severity: Low-Medium

- The saved PDF is the IRS template filled and flattened, so page size, margins and page breaks are the IRS's own - good. Risks are elsewhere:
- Template edition: page-1 text of the layout files shows mixed years; I could confirm "(2026)" on 52 of 101 layouts, "(2025)" on 1 (Form 4562), and a draft notice on 1 (Schedule 3-A). A draft or prior-year form in a "download all" file would be rejected on paper. Needs a per-form edition check before the feature ships (see `docs/IRS-Forms/2026` status csv).
- Stale data can be saved (SR-29).
- The browser-print path still exists (Form 8862 statement; fallback when a template is missing). It prints "only the form" by hiding everything else (`utils/print-tax-form.ts`, `styles.scss:1394-1407`) and removes its marks after 1 second on browsers that do not block in `print()`; `@page { size: letter; margin: 0 }` relies on the user's printer accepting zero margins (many clip about 0.25 in).
- "Save as PDF" opens a new tab that first says "Preparing the PDF…"; if the export fails the tab is closed and an error line appears back on the form - easy to miss.
- On screen each page has a heavy shadow (`0 4px 24px rgba(0,0,0,0.18)`, 33 files; 4 files use `0 2px 8px`), page max width 8.5in; at 1366 px with the 320 px sidebar the page fits (816 px of about 1,000 px).

---

## D. After compute

### SR-31 Nothing happens on screen after "Compute return" succeeds
Screen(s): top bar - `components/app.topbar.ts:228-308` | Kind: UX | Severity: High

What the user sees: the button reads "Computing…", then goes back to "Compute return". No message, no navigation (deliberate, comment at `:297-303`), no result. The user stays on whatever input screen they were on. To see the result they must know to open Tax Return > "Form 1040" and read line 34 or 37 on page 2 of an IRS form.

Why it hurts: the one moment the product exists for - "do I get money back or do I owe?" - has no screen.

Suggested direction: after a successful calculation show the result (SR-32) or at least a confirmation with the headline number and a button "See your return".

Shared by: whole app.

### SR-32 There is no plain-language summary of the return
Screen(s): none exists; nearest: `components/optimizer-comparison-panel.component.ts:31-116` (joint vs separate: "Total tax (line 24)" only, shown on top of Form 1040) | Kind: UX / Language | Severity: High

What is missing, in the order a non-expert asks:
1. Refund or amount owed - big, with the date it is due or how the refund will be paid.
2. How we got there, six lines: income - adjustments and deductions (standard or itemized, and which was better) - taxable income - tax - credits - payments already made (withholding, estimated).
3. Per person / per return when there are several (joint vs two separate, a dependent's own return) - the optimizer panel covers only total tax, with line numbers in the labels.
4. What changed since last time ("your refund went up $420 after you added the 1098-T").
5. Notes still open (SR-28) and what is left to do (pay, sign, file).
6. The list of forms in the return with one line each on why it is there (uses SR-17 `reason`), and the download button (SR-20).
7. Effective tax rate and marginal bracket are nice-to-have.
All the numbers are already in the `form1040` part of the response.

Suggested direction: a "Summary" item as the first row of the Tax Return section (and the landing place after compute); the IRS forms follow it as "The forms we filled in for you".

Shared by: whole app.

### SR-33 Blank forms look the same as computed forms
Screen(s): 60 shared-wrapper previews + 15 "always render" templates | Kind: Trust | Severity: Medium

What the user sees: before any calculation, or for a form not in the return, a complete IRS form with empty boxes and a working "Save as PDF" button.

Why it hurts: the user cannot tell "not calculated", "not needed" and "calculated, all zero" apart, and can save an empty official-looking form.

Suggested direction: do not draw a form that is not in the return; before compute show the message from SR-27 instead of the form.

Shared by: 75 previews.

---

## E. Inconsistencies between the wrappers (counts and places)

### SR-34 Statement titles: four styles in 50 screens
Kind: Consistency | Severity: Low
- Long dash + IRS title: 31 ("Form 1099-INT — Interest Income").
- Parentheses: 10 ("Form 1095-A (Health Insurance Marketplace Statement)", "Form SSA-1099 (...)", "Form W-2GU (Guam)").
- Hyphen: 4 ("Form 1099-MISC - Miscellaneous Information", the three K-1s; the K-1s also show `&#x27;` entities in source and two of three drop the ending "etc.").
- Number only: 5 ("Form W-2", "Form W-2G", "Form 1042-S", "Form 3921", "Form 5498") - the most used statement, W-2, has the least helpful title.
- Titles also differ from the picker for the same form: picker "Proceeds from Broker Transactions" vs screen "Proceeds From Broker and Barter Exchange Transactions" (1099-B); picker "Digital Asset Proceeds" vs screen "Digital Asset Proceeds From Broker Transactions" (1099-DA).
Places: `<h3>` near line 18 of each `forms/form-<id>.component.ts`. 45 of 50 wrap it in `.form-header`, 5 do not.

### SR-35 Statement Save button: three looks
Kind: Consistency / UI | Severity: Low
- 47 screens: filled primary button in `.actions`, right-aligned.
- 3 K-1 screens: outlined button in `.pdf-verify-actions` (`forms/form-schedule-k1-1041.component.ts:45`, `-1065:55`, `-1120s:62`).
- Form 2439 (generic screen): two Save buttons (`forms/form-capital-statement.component.ts:135, 143`).
- `.actions` spacing: 13 screens `margin-top: 2rem`; 1 `1rem`; 1 centred with `0.75rem`; the rest inherit global rules.
- Label switches between "Save" and "Verify & Save"; no statement screen has Clear, and none has the Previous / Next bar that personal screens have, so a statement screen is a dead end in the guided order.

### SR-36 The bar above a statement is built from two unrelated parts
Screen(s): `shell/shell.component.ts:391-401`, `shell/shell.component.scss:405`, `components/statement-entry-toolbar.component.ts:41-67` | Kind: UI / Consistency | Severity: Low
- "Entry" selector + "Add another" + "Delete" come from one component (hidden until entries load), "Upload statement" from the shell; the container spaces them apart, so Upload sits alone at the left until the entry list loads, then jumps to the far right.
- The bar sits outside the white card, on the grey page background, with `padding: 0 1.5rem`; the card below has its own padding - the bar's edges do not line up with the form's edges (from CSS, not measured).
- Upload (the main action) is an outlined button, the same weight as "Add another"; "Delete" (red outline) sits between them.
- Button words: "Add another" (statement copy), "Add spouse" / "Add dependent" (person tabs), "Delete" (copy) vs "Delete selected" (person) vs "Remove" (picker confirm) for the same kind of action.

### SR-37 Return-form frames: small differences that add up
Kind: Consistency / UI | Severity: Low
- Card padding rule written three ways (10 x `.form-card.tax-return-card { padding: 1rem }`, 5 x `.tax-return-card { padding: 1rem }`, rest in scss files).
- Order of elements differs: shared wrapper = title, note, toolbar, form; Form 1040 = note, joint-vs-separate panel, empty message, toolbar, form (no title); Form 4972 = title, note, copy switch, empty message, toolbar, form.
- Toolbar is right-aligned above the form; the copy switch is left-aligned in some (Form 4972) and inline in others.
- Loading line "Loading <title> template…" and error box are pasted in 10+ files.
- Page shadow two strengths (33 vs 4 files).
- Sidebar icon: every return form uses the PDF icon; "Form 8862 statement" uses a plain file icon; statements all use the plain file icon - the icon carries no meaning in either list.
- File names of saved PDFs: owner suffix before the year in most, after the year in one (SR-20).

### SR-38 Words for the same thing differ between the three kinds of screen
Kind: Language / Consistency | Severity: Low
- Statement copies: "Entry", "entry", "#1"; return copies: "Copy:", "Person:", "First"; picker: "statement forms"; checklist: "Statements to enter", "1 entered".
- Calculate: "Compute return", "Computing…", "the last computation", "compute the tax return to populate this form", "generate the Form 1040 preview", "Compute anyway". "Compute" and "populate" are not everyday words; "Calculate my return" would be.
- People: tabs say "Family Head" (comments) / first names; forms say "You", "you", "taxpayer", "Spouse", "spouse", "this spouse" ("No Form 8919 ... data for this taxpayer yet").
- Section name "Applications" in the sidebar holds "Extension of time", "Refund and amount owed", "Estimated tax payments" - not in my area, but it sits between Deductions and Tax Return and the brief's sidebar order does not mention it.

---

## Top 10

1. **SR-32 / SR-31** No result screen: after "Compute return" nothing appears, and there is no plain summary (refund or amount owed, income, deductions, tax, credits, payments).
2. **SR-16 / SR-17** Tax Return lists 113 forms for every return; there is no single "this form is in the return" signal - 106 hand gates in four shapes, 12 forms with none, and the gates read the household return instead of the tab's return. Recommend one backend list per return.
3. **SR-18** Order is alphabetical (Form 1040 fourth, schedules last). Recommend: on screen 1040 -> schedules -> forms by number; in the downloaded file IRS attachment sequence (table read from the assets is in SR-18).
4. **SR-20** "Download all" does not exist; all 105 forms can already be produced as PDFs in the browser, but only while their preview is open. One combined PDF is the cheaper and better first step; zip second.
5. **SR-19 / SR-21** "Show all fields" is on 105 forms in 44 separate copies with no environment flag; plus 10 other developer-only things visible to users.
6. **SR-3** A statement type saved by one person disappears from the other person's tab, and the picker's only action then deletes it (from code - confirm live).
7. **SR-1 / SR-2** 51 statement types shown as form numbers with IRS titles; no plain words, no search, no "common" set, groups that mislead.
8. **SR-8 / SR-9** Upload overwrites the open copy, refuses iPhone HEIC photos, takes one file for one known type, and after reading shows no marks or confidence on what to check.
9. **SR-5 / SR-4** Copies are "#1, #2" for the whole household with no payer or owner name; ownership depends on an SSN box.
10. **SR-26 / SR-12** No tracing in either direction: a return number cannot be traced to its source, and a saved statement does not say where it went.

## Open questions for the owner

1. "Print" vs "Save as PDF": the buttons say "Save as PDF" and open a new tab (your 2026-12-03 decision). Keep that wording, or one button "Print or save"?
2. Download all: one combined PDF, a zip, or both? Include worksheets "for your records"? Include a list of the statements entered? A summary cover page? Should the person's name be in the file name?
3. May the download be allowed while the return is stale (answers changed after calculation) or has unresolved "Must fix" notes? Before payment?
4. Forms with no attachment sequence number (172, 4547, 8833, Schedule A of Form 4136): where do they go in the file? Form 4868 is filed separately - show it under Tax Return at all, or under "Applications" where its input lives?
5. Main return: should the list show only the one that applies (1040 or 1040-SR or 1040-NR or 1040-SS)? Who decides 1040 vs 1040-SR for a filer aged 65+ (the IRS lets them choose)?
6. Should a form that is computed but all zero / not required (Schedule B under $1,500) be listed? IRS rule = not filed, so hide; confirm.
7. "Show all fields": hidden for everyone in production, or still available to the support role?
8. Statements: is one household-wide list of chosen types intended, or should each person choose their own?
9. Is a "common statements first" shortlist acceptable, and which ones?
10. Are the IRS PDF templates in `public/irs` all final 2026 editions? (One layout carries draft text; one shows 2025.)

## What I did not cover

- Nothing was seen live: no screenshots or measurements existed in `screens/` or `data/`; spacing, alignment and wrap claims come from CSS and should be checked at 1366x768, 1440x900 and 1920x1080.
- The inside layout of statement screens and return forms (frozen).
- Which statement types the document reader supports, and reading accuracy.
- The correctness of each of the 106 commented gates against IRS filing rules; only their shapes were counted.
- Attachment sequence numbers were read by script from layout text; a few look doubtful (Form 8283 "36", Form 8859 "106") and five were not found.
- The edition (year / draft) of every PDF template - spot check only.
- Tax scenarios screen, checklist screen and Get started steps beyond their links to statements; help modal content; keyboard and screen-reader behaviour of the toolbars; the dependent-tab variations in detail; the admin / support dashboard; payment gate wording.
- Backend performance or size impact of a combined download (75 MB of assets are fetched per form on demand).
