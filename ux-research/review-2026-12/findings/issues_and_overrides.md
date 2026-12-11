# Issues in the user's input: how they are shown, corrected and overridden

Reviewer area: issues / warnings / overrides. Date 2026-12-10. **Everything here is from source code, not seen live**
(no browser, no build). Counts come from a script over the Java sources (`new TaxReturnFlag(` call sites) and over
`us-tax-ui/src/app/data/flag-form-links.ts`; they are close, not exact to the last unit (15 call sites build their code
from a variable and could not be resolved; 188 codes carry a `_TAXPAYER` / `_SPOUSE` suffix and are counted once).

Contents: 1 What exists - 2 Five walk-throughs - 3 Findings (IS-1 .. IS-34) - 4 Missing - 5 Design analysis -
6 Open decisions for the owner - 7 Top 10 - 8 Not covered.

---

## 1. What exists today

### 1.1 The pieces

| Piece | Where | What it does |
|---|---|---|
| Flag object | `us-tax-be/.../microservices/TaxReturnFlag.java` | `code`, `message` (one finished sentence block), `blocking` (true/false), optional `formId`, `dependentId`, `owner` ("spouse"/"dependent"), derived `nonOverrideable`. No severity beyond the boolean, no field id, no amount, no category, no "what changes if you ignore it". |
| Non-overrideable list | `NonOverrideableFlags.java` (738 lines) | A hand-kept set of 163 codes. A blocking flag in the set can never be bypassed. |
| Compute gate | `TaxReturnComputeRunner.java:58-99, 102-143` | Any non-overrideable blocking flag: HTTP 409 + the whole flag list, always. Any other blocking flag: 409 unless the caller sent `overrideFlags=true`. Override is **one boolean for the whole return**, not per flag. |
| Flag preview | `GET /api/tax-return/flags` (`TaxReturnResource.java:119-162`) | Runs a full `prepare()` of the household return, plus the spouse's separate return, plus each dependent's own return, and merges the flags. One calculation at a time per account (a second tab gets 429). |
| Saved flags | `entity/TaxReturnFlag.java` (`tax_return_flag`) | Saves `code`, `message`, `blocking`, `idx` only. `formId`, `dependentId`, `owner` are not columns. No "overridden", no "acknowledged", no reason, no time. |
| Override audit | `TaxReturnComputeRunner.java:96-97` | One audit row `tax_return_compute`, details `"overrideFlags=true flagCount=N"`. Not which flags, not their text. |
| Scenario pre-check | `components/scenario-warnings-dialog.component.ts`, `service/scenario-check.service.ts` | Before compute: "Before we compute - You ticked N tax scenarios ... but the information they need has not been entered." Buttons "Compute anyway" / "Go to Your checklist". The choice **and the warnings shown** are recorded (`POST /api/tax-scenarios/compute-warnings`). |
| Compute dialogs | `components/app.topbar.ts:255-292` | Non-overrideable present: alert "Fix these items first" with one OK button. Otherwise confirm "Items to review" with "Compute anyway" / "Review first". Both show the flag messages as a numbered plain-text list. |
| The list of issues | `forms/form-your-checklist.component.ts` (Get started > Your checklist, step 4) | Four groups: Your information, Statements to enter, Forms to fill in, **Messages from your return**. The last group is the only place where every flag is listed with a button. |
| Flag -> screen map | `data/flag-form-links.ts` (1,474 lines) | 944 exact codes + 348 prefix entries -> a sidebar form id. Screen level only. |
| Required personal fields | `utils/personal-requirements.ts` | 12 Personal forms have a rule list (identification, address, filing status, digital assets, campaign fund, third-party designee - taxpayer and spouse copies). |
| Save message | `utils/saved-status.ts` | "Saved" (green, clears after 3 s) or "Saved. Some required fields are not completed yet: First name, Date of birth." (amber, stays). |
| Banner | `components/status-banner.component.ts` | One line of bold text in a coloured box at the **top** of the screen. Tones success / error / warning / info. No icon, no link, no close button. |
| Field error | per-screen `<div class="error">` | Red text under the field, shown once the field was touched or the form submitted. |
| On-screen warnings | per-screen, many class names (see IS-13) | Amber/other notes computed in the browser; a few mirror backend flags by hand. |
| Statement box check | `utils/statement-box-checks.ts` (+ backend `StatementBoxChecks.java`) | 4 statement types (Form W-2, W-2G, 1099-R, 1099-DIV): amber text under the statement, e.g. box 2 more than box 1. Same check raised again at compute as an advisory flag. |
| Load lock | `service/load-failure.service.ts`, `form-actions.component.ts` | A screen whose saved answers could not be read cannot be saved ("Unable to load saved data."). |
| Unsaved changes | `components/unsaved-changes-dialog.component.ts` | "Leave without saving?" Save / Leave / Stay - asked by Prev, Next, sidebar, Compute return. |
| Amount limit | `service/amount-limit.interceptor.ts` | "An amount on this screen is too large to save (...)". Dialog. |
| Stale result banner | `pure-pdf-preview.component.ts:51` and 6 return forms | "Inputs have changed since the last computation. Click "Compute return" in the header to refresh." |
| Comparison panels | `optimizer-comparison-panel`, `eic-comparison-panel` | Show their own red `.error` text; the EIC panel lists blocking flag messages as plain bullets ("Complete the rest of your return first, then come back to compare."). |

### 1.2 Save-time vs compute-time

- **Save never blocks on missing or contradictory answers** (house rule "save partial + warn"). The server refuses a save
  only for a malformed SSN/ITIN/ATIN (`TinValidator`, 400), an unknown form id, an amount above 10^15, or an unreadable
  screen. Everything else is saved as typed.
- **All tax logic checks run only inside the compute** (`prepare()`), i.e. when the user presses "Compute return" or opens
  "Your checklist". Between those two moments nothing re-checks the return.
- A small, uneven set of checks is **duplicated in the browser** so the user sees them while on the screen (filing status
  conflicts, three pension stops, W-2 box checks, required fields on ~10 screens). The duplicates have their own wording.

### 1.3 Counts

| What | Count |
|---|---|
| Places in the backend that raise a flag (`new TaxReturnFlag(`) | 1,195, in 358 Java files (291 in `TaxReturnComputeService.java`) |
| Distinct flag codes | about 1,130 patterns (about 1,300 once `_TAXPAYER` / `_SPOUSE` copies are counted) |
| Blocking ("Must fix") | about 339 codes (30%) |
| ... of which can never be overridden | about 125 found at a raise site; the list itself holds 163 codes (11 of them are raised nowhere I could find, e.g. `FORM_8933_*`, `FUEL_TAX_CREDIT_*`; either dead entries or built from variables) |
| ... of which can be overridden ("Compute anyway") | about 214 codes |
| Advisory ("Note") | about 783 codes (70%) |
| Codes whose blocking value depends on the situation | 15 |
| Flags that reach a **screen** (UI map or backend `formId`) | about 1,098 of 1,114 resolvable codes (99%). 13 are deliberately `null`, 3 have nothing (`FORM_8862_*`, `EIC_TIEBREAKER_LOST`, `DEPENDENT_TIEBREAKER_LOST`). |
| Flags that reach a **specific field / box / row** | **0**. There is no field id anywhere in the model. |
| Flags that name the statement or row in a structured way | 247 raise sites set `formId` (228 codes); 10 set `dependentId`. The row ("sale 3", "Child 2", "W-2 from Acme") is only inside the sentence. |
| Flags with an amount | about 454 raise sites (38%) put a dollar figure in the sentence (`FlagAmounts.usd`). None carries the amount as data, and none says what it does to the tax or refund. |
| Screens the links point to | 123 different screens. Busiest: Standard or itemized deductions (68 codes), Capital gain/loss (45), Like-kind exchanges (45), Other incomes (37), Depreciable assets (34), Filing status (29). |
| Message length (characters, fixed text only; names and amounts add more) | median 281; quarter under 205; quarter over 368; 10% over 476; 98 messages over 500; 22 over 800; longest about 1,313 (`MEDICAID_WAIVER_NOTICE_2014_7_HOME_SHARING_VIOLATION_*`) and 1,235 (`FORM8919_CODE_H_1099_*`). Only 25 are under 80. |
| Messages that name an IRS form or schedule number | 876 of 1,195 (73%) |
| Messages that name a line number | 489 (41%) |
| Messages that cite a code section, publication, notice or regulation | 342 (29%) |
| Messages that name the screen to open in words | 268 (22%) |
| Personal input screens (not return previews) | about 174 component files |
| ... that show the top banner | 153 |
| ... that list the missing required fields after Save | about 10 (the 12 rule sets in `personal-requirements.ts`) |
| ... that only ever say "Saved" | about 92 |
| Screens with red `.error` text under fields | 107 uses, concentrated in about 30 files |
| `aria-invalid` anywhere in forms | 0 |
| `scrollIntoView` / `.focus()` to a problem field | 1 file each |

---

## 2. The current experience, five cases (from code)

### Case A - a missing required fact: date of birth left blank

1. On **Identification**, if the user touches the box and leaves it empty: red text under it, "Date of birth is required."
   (`form-identification-taxpayer.component.ts:145`). If they never touch it, nothing shows.
2. **Save** works. Top banner, amber, stays: "Saved. Some required fields are not completed yet: Date of birth." The page
   does not scroll to the box; the box itself gets the red text because the form is now "submitted".
3. The user moves on. Nothing in the sidebar marks Identification as incomplete.
4. **Your checklist** (if they open it): row "Identification - Still needed: Date of birth - Incomplete - [Finish]". And,
   lower down under "Messages from your return": a red triangle row "Your date of birth is required. Enter it on
   Identification." - "Must fix" - [Fix]. The same fact appears **twice on the same page** in two groups with two wordings.
5. **Compute return** (if they did not open the checklist): the return is not computed. If this is the only blocking flag
   the dialog is "Items to review - We found 1 item(s) that need review before computing your return: 1. Your date of birth
   is required. Enter it on Identification. Do you want to compute anyway?" [Review first] [Compute anyway].
   `MISSING_TAXPAYER_DATE_OF_BIRTH` is **not** on the non-overrideable list, so a return with no date of birth can be
   computed (the age-65 deduction, EIC age test, dependency tests all read it).
6. "Review first" just closes the dialog. The user stays where they were. No link.
7. Clicks to the field from the dialog: close (1) -> find and click the person tab if needed -> open Personal in the
   sidebar -> Identification (2-3) -> scroll to the box. **No highlight** unless the screen was saved before in this visit.
8. After fixing: Save -> "Saved" for 3 seconds. The checklist row and the message stay as they were until the checklist is
   reopened (it re-runs the whole check each time it is opened; "Checking your return..."). There is no "check again" button.

### Case B - a conflict between two screens: Filing status says Single, a spouse is entered

1. On **Filing status** the browser copy of the rule shows red text under the question right away:
   "Married people can't file as single. Choose married filing jointly or married filing separately (or head of household
   if you are considered unmarried)." (`form-filing-status-taxpayer.component.ts:169, 850`). Good - but it is the same red
   as "Filing status is required.", and Save still works and says "Saved".
2. If the conflict is created from the **other** screen (the user later adds a spouse on the Spouse tab), nothing on that
   screen says anything. The Filing status screen is not open, so its check is not running.
3. **Compute return**: alert "Fix these items first - We can't generate your return until 1 item(s) are fixed: 1. You
   answered that you were not married for 2026, but a spouse is entered on this return. Remove the spouse, or change the
   answer and filing status on the Filing status form. Open the form(s) named above, fix the issue, then try again." [OK].
4. The message names **one** of the two screens in words; the other side of the conflict (the Spouse tab) has no button,
   and the dialog has no button at all.
5. In **Your checklist** the row has one [Fix] button -> Filing status. A conflict has two ends but the model
   (`formId` is one string) can point to only one.
6. The wording differs between the two layers (browser: "Married people can't file as single..."; server: "You answered
   that you were married for 2026, so you can't file as single..."). Two authors, one rule.
7. After fixing: same as case A - no automatic re-check, no confirmation that the conflict is gone until compute or
   checklist is run again.

### Case C - a statement that looks wrong: W-2 box 2 larger than box 1

1. On the **Form W-2** screen, as the boxes are typed, amber text under the form (`form-w-2.component.ts:259`):
   "Box 2 (federal income tax withheld, $50,000.00) is more than box 1 (wages, $5,000.00). Box 2 is usually not more than
   box 1, though pre-tax deductions such as 401(k) deferrals, which are left out of box 1, can explain it. Check these boxes
   against the paper Form W-2." The two boxes themselves are **not** highlighted (statement layout is frozen; the note is
   outside the form).
2. Save works. No banner about it.
3. **Compute return**: this is an advisory flag (`W2_WITHHOLDING_MORE_THAN_WAGES`, `StatementBoxChecks.java:52`), so the
   compute succeeds and **nothing is shown**. The return now carries $50,000 of withholding on line 25a and a large refund.
4. The only later reminder is a grey "Note" row at the bottom of Your checklist, after all Must-fix rows, among every other
   note (attach-a-statement reminders, carryforward information, "filled from Form 1098" etc.).
5. This is the most dangerous class - a likely typing or reading error with a big effect on the refund - and it gets the
   weakest treatment of all three levels. Only 4 statement types have such a check at all.
6. If the W-2 came from an upload there is no way to look at the uploaded page next to the boxes (the file is sent for
   reading and, from code, not kept), and no mark on which boxes were read by the machine with low certainty.

### Case D - an overrideable stop

Example: `CAPITAL_SALE_BASIS_BLANK` - "These sales have proceeds but no cost or other basis: ... A blank basis is figured as
$0, so the whole sale price is taxed as gain. Enter the basis on the statement ...".

1. Learned only at **Compute return** (or on the checklist). Dialog "Items to review ... Do you want to compute anyway?".
2. "Compute anyway" re-sends the compute with `overrideFlags=true` for the refused returns (`computeOverriding`). The return
   is computed and saved.
3. **How it is made**: one click, for **all** overrideable stops at once. If there are six, the user cannot accept two and
   go fix four. No reason is asked. No "I understand that ..." sentence specific to the item.
4. **How it is recorded**: audit row "overrideFlags=true flagCount=6". Not which six. The saved flag rows have no
   "overridden" mark. (Compare: the scenario pre-check records the exact warnings and the choice.)
5. **How it is shown later**: it is not. Form 1040 shows no mark; the checklist still shows the row as "Must fix" in red
   and "Everything on your checklist is done" can never appear; the step bar's step 4 never gets its tick.
6. **Next time** the user presses Compute return (after any small edit) the same dialog comes back with the same six items,
   every time, for the rest of the season.
7. **Undo**: there is nothing to undo because nothing is remembered - but equally nothing to show before filing.
8. The dialog default focus is the "no" button ("Review first") - good.

### Case E - a stop that cannot be overridden

Example: `STATEMENT_DOES_NOT_BELONG_TO_FAMILY` (a W-2 whose SSN matches nobody on the return).

1. Learned at **Compute return**: "Fix these items first - We can't generate your return until 1 item(s) are fixed: ...
   Open the form(s) named above, fix the issue, then try again." [OK].
2. If there are also overrideable stops, **they are not listed** in this dialog (only the non-overrideable ones are); the
   user fixes this one, presses Compute again and then meets the second dialog. Two rounds.
3. In Your checklist the row looks **exactly like** an overrideable stop: same red triangle, same "Must fix" pill. The
   difference appears only at compute time.
4. Some non-overrideable messages end with "This requirement cannot be overridden." (19 raise sites); most do not.
5. No button in the dialog; the flag does carry `formId` (the statement type), so the checklist button opens the W-2 screen,
   but not the entry: with three W-2s the user lands on whichever entry is selected and must find the right one from the
   name inside the sentence.
6. A user who cannot fix it (for example a real edge case the rule does not foresee) has **no way out** in the product:
   no "ask support about this item", no reference number to quote. The whole return - and every return form preview -
   stays empty or stale.
7. Because there is no computed return, there are also no figures to look at while deciding how to fix it.

---

## 3. Findings

Format per the brief. "Shared by" = how many screens or flags share the issue.

### IS-1 Problems are found only when the user asks for a compute
Screen(s): whole app; `TaxReturnComputeRunner.java:58`, `app.topbar.ts:225-300`, `form-your-checklist.component.ts:374` |
Kind: UX | Severity: **High** |
What the user sees: nothing while they work; then, on "Compute return", a dialog with up to dozens of numbered paragraphs.
Why it hurts: the user learns about a mistake on screen 3 after finishing screen 40; the context is gone and the list is
long. An ordinary filer reads the first item and gives up.
Direction: check continuously (after each save, in the background) and show the result where the user is: on the screen,
in the sidebar, and in one Review place. Compute becomes "show me my return", not "tell me what is wrong".
Shared by: all ~1,130 flags.

### IS-2 Stops are delivered as a wall of plain text in a modal with no links
Screen(s): `app.topbar.ts:263-274, 346` (`formatFlags`) | Kind: UX | Severity: **High** |
What the user sees: "We can't generate your return until 3 item(s) are fixed:" then "1. ...", "2. ...", "3. ..." each a
paragraph of 200-500 characters, in a 32rem-wide box that scrolls (60vh), then "Open the form(s) named above, fix the issue,
then try again." [OK].
Why it hurts: the dialog must be closed before anything can be done, and then the text is gone. Nothing to click, nothing to
copy from, nothing remembered. "item(s)", "form(s)" read like a machine.
Direction: no modal list. On a stop, take the user to the Review place with the same items as rows with buttons.
Shared by: every blocking flag (about 339).

### IS-3 The one list with buttons is hidden in "Get started", step 4, bottom group
Screen(s): `form-your-checklist.component.ts:166-195` | Kind: UX | Severity: **High** |
What the user sees: "Messages from your return" is the fourth group on "Your checklist", under Your information, Statements
to enter and Forms to fill in. The compute dialogs do not mention it. Only the scenario dialog has a "Go to Your checklist"
button.
Why it hurts: a user who is told "Fix these items first" is never told that a clickable list of the same items exists.
"Get started" is where one begins, not where one expects the final check.
Direction: a first-class "Review" entry (sidebar bottom / top bar, with a count), and every stop dialog replaced by going there.
Shared by: all flags.

### IS-4 A link reaches the screen, never the field
Screen(s): `flag-form-links.ts`; `TaxReturnFlag.java` (no field id); `form-your-checklist.component.ts:384-389` |
Kind: UX | Severity: **High** |
What the user sees: [Fix] opens e.g. "Standard or itemized deductions" at the top. 68 different messages point to that one
screen; 45 to Capital gain/loss; 45 to Like-kind exchanges. No scroll, no highlight, no message beside the field. For a
statement it opens the statement type, not the entry.
Why it hurts: on a long screen the user must re-read the paragraph (which they can no longer see - it stayed on the
checklist) and hunt for the question. With several entries they must guess which one.
Direction: each flag carries a target: screen + section + field (+ row / entry id). Arriving from an issue scrolls to the
field, opens its gated section, outlines it and shows the issue text beside it.
Shared by: 100% of flags (0 have a field target).

### IS-5 Three different levels look like two, and the two "must fix" kinds look the same
Screen(s): checklist rows (`:176-186`), compute dialogs | Kind: UX / Trust | Severity: **High** |
What the user sees: red triangle + "Must fix" for both a stop that can be skipped with "Compute anyway" and a stop that
can never be skipped; grey "Note" for everything else - from "box 2 is more than box 1, check your W-2" to "Attach a
statement to your return" to "$1,200 of the credit carries to next year" to "filled from Forms 1098".
Why it hurts: "Must fix" is not true for 214 of 339 blocking codes (the user may compute anyway). "Note" hides likely
data-entry errors among pure information. The user cannot tell "you must", "please check" and "for your information" apart.
Direction: a real taxonomy (section 5.1) with its own colour, icon and word per level, the same on every surface.
Shared by: all flags.

### IS-6 Advisory flags are silent after a successful compute
Screen(s): `app.topbar.ts:293-304`; `tax-return.service.ts:491` (flags kept in a signal nobody shows) | Kind: UX / Trust |
Severity: **High** |
What the user sees: after "Compute return" succeeds - nothing. No "3 things to check", no count, no navigation. About 783
codes (70% of all) can only ever be seen by opening Get started > Your checklist.
Why it hurts: this group contains the "your refund is probably wrong" checks (case C) and the "attach this statement"
instructions the user must act on before filing (about 87 raise sites say attach / keep).
Direction: after compute, a quiet result line - "Your return is ready. 2 things to check, 4 notes." -> Review.
Shared by: about 783 codes.

### IS-7 Override is all-or-nothing, with no reason, no record of what was overridden, and no trace on the return
Screen(s): `app.topbar.ts:268-279`; `TaxReturnComputeRunner.java:85-97`; `entity/TaxReturnFlag.java` | Kind: Trust | Severity: **High** |
What the user sees: "Do you want to compute anyway?" for N items at once. Afterwards the return shows no sign.
Why it hurts: (a) cannot accept one and fix another; (b) the product cannot later show "you chose to continue with these 2
items" before filing; (c) support and the owner cannot tell from the audit row which rules were bypassed; (d) nothing
protects the product if a user later says "the program let me".
Direction: per-item acknowledgment with the item's own consequence sentence, an optional short reason, saved with the item
(who, when, the text shown, the values at that time), listed before filing, undoable.
Shared by: about 214 overrideable codes.

### IS-8 An override is forgotten at once: the same dialog returns on every compute
Screen(s): `app.topbar.ts:268`; no stored acknowledgment anywhere | Kind: UX | Severity: **High** |
What the user sees: every "Compute return" press brings back "Items to review ... Compute anyway" with the same items.
Why it hurts: trains the user to press "Compute anyway" without reading - a new, real problem added to the list later is
approved blind.
Direction: an acknowledged item stays acknowledged until the facts under it change (then it comes back, marked "changed
since you accepted it").
Shared by: about 214 codes.

### IS-9 After an override the checklist can never be "done"
Screen(s): `form-your-checklist.component.ts:341-346` (`allDone` needs no blocking flag); `get-started-steps.component.ts:92` |
Kind: UX / Consistency | Severity: Medium |
What the user sees: the row stays red "Must fix" although the return was computed with it; "Everything on your checklist is
done. You can compute your return." never appears; step 4 never gets its tick.
Why it hurts: the product says two opposite things: "must fix" and "here is your computed return".
Direction: an accepted item shows as "Accepted by you on <date> - Undo" and counts as handled.
Shared by: about 214 codes.

### IS-10 When a hard stop is present the overrideable stops are hidden until the next round
Screen(s): `app.topbar.ts:258-266` | Kind: UX | Severity: Medium |
What the user sees: dialog lists only the non-overrideable items; after fixing them the next compute shows a second dialog
with the rest.
Why it hurts: two or more rounds; the user thinks they are finished after the first.
Direction: always show everything, grouped by level.
Shared by: any return with both kinds.

### IS-11 No per-screen or per-section status anywhere in the navigation
Screen(s): `shell.component.ts` sidebar (no badge / tick / count on items; `:865`) | Kind: UX | Severity: **High** |
What the user sees: a sidebar of up to ~170 plain labels. Nothing says "done", "has a problem", "not started".
Why it hurts: the user cannot see where they are, what is left, or where the problems are without going to the checklist
and coming back.
Direction: a small mark per item (blank = not started, tick = complete, red dot + count = must fix, amber dot = check) and
a rolled-up count on each section header and each person tab.
Shared by: every screen.

### IS-12 Stale state: nothing clears after a fix, and "No problems" / "Must fix" can both be out of date
Screen(s): checklist loads flags once per opening (`:374`); banners `pure-pdf-preview.component.ts:51` | Kind: UX / Trust |
Severity: **High** |
What the user sees: after fixing a field and saving, only "Saved". To know whether the problem is gone they must open the
checklist again (a full recompute of up to three kinds of return, "Checking your return...") or press Compute return.
Meanwhile return forms show "Inputs have changed since the last computation. Click "Compute return" in the header to
refresh." - a different sentence on 5329 ("Inputs changed. Click "Compute return" to refresh.").
Why it hurts: no feedback loop. Users cannot learn that what they did was right.
Direction: after each save re-check in the background and update the item, the screen summary and the sidebar marks.
While the check is running say so ("Checking..."), never show an old verdict as current.
Shared by: all flags; 7 return-form files carry the stale banner in 2 wordings.

### IS-13 On-screen warnings use many unrelated looks
Screen(s): personal screens | Kind: Consistency / UI | Severity: Medium |
What the user sees (class names, from templates): `error` (107), `field-warning` (95), `warning-note` (20),
`warning-banner` (11) + `warning-strong` (9) + `warning-info` (4), `upload-warning` (8, used for things that are not about
uploads), `advisory-hint` (11), `advisory` (5), `info-note warning` (4), `out-of-scope-warning` (4), `notice2014-warning`
(4), `manual-qualified-advisory` (4), `box-warning` (4), `error-msg` (4), `stop-note` (2), `review-banner warn` (2),
`section-instructions warn` (6) - at least 16 styles for "something needs your attention", each with its own local CSS.
Why it hurts: the same level of seriousness looks different from screen to screen; a red text can be "required", "wrong
format", or "this will block your return".
Direction: three shared components only - field message, screen summary, inline note - each with the three levels.
Shared by: about 41 screen files.

### IS-14 "Save partial + warn" is implemented on about 10 screens; about 92 only say "Saved"
Screen(s): `utils/saved-status.ts`; `utils/personal-requirements.ts` (12 rule sets); `setStatus('Saved'` in 92 files |
Kind: Consistency / UX | Severity: **High** |
What the user sees: on Identification: "Saved. Some required fields are not completed yet: Date of birth." On Capital
gain/loss, Rental income, Depreciable assets and about 90 others: "Saved" - even when the answers on the screen will stop
the compute.
Why it hurts: "Saved" in green reads as "this screen is fine". The screens with the most blocking rules (deductions 68
codes, capital 45, like-kind 45) give the least feedback at save time.
Direction: after every save show the screen's own issue summary from the same engine that feeds Review (not a second,
hand-kept list).
Shared by: about 92 of about 105 saving screens.

### IS-15 The same rule is written twice, in two places, with two wordings
Screen(s): `personal-requirements.ts` vs backend `MISSING_*` flags; `form-filing-status-taxpayer.component.ts:799-850` vs
`FilingStatusConsistency.java`; `form-pension-annuity-income-taxpayer.component.ts:2299-2322` vs three pension flags;
`statement-box-checks.ts` vs `StatementBoxChecks.java` | Kind: Consistency / Trust | Severity: Medium |
What the user sees: checklist shows "Identification - Still needed: Date of birth" **and** "Your date of birth is required.
Enter it on Identification." on the same page. Filing status says "Married people can't file as single..." on the screen
and "You answered that you were married for 2026, so you can't file as single..." in the dialog.
Why it hurts: looks like two problems; the two copies can drift (the comments in code say "Mirrors backend ..." - a
promise kept by hand).
Direction: one source. The browser shows what the server check returned for this screen; only pure format checks (SSN
digits, a date that is not a date) live in the browser.
Shared by: 4 known mirror sets; 12 required-field rule sets.

### IS-16 Field errors appear only after touch or submit, and never get focus
Screen(s): e.g. `form-identification-taxpayer.component.ts:641-655`; `scrollIntoView` in 1 file, `.focus()` in 1 |
Kind: UX / A11y | Severity: Medium |
What the user sees: after Save the banner at the top lists field names; the red texts are somewhere below. On a long screen
they are off-screen. Nothing scrolls. The names in the banner are not links.
Why it hurts: on screens several pages long the user has to hunt.
Direction: summary items are links; first problem gets focus after a save that found problems.
Shared by: all saving screens.

### IS-17 Errors are not announced or tied to their fields for assistive technology
Screen(s): all personal screens | Kind: A11y | Severity: Medium |
What the user sees / hears: `aria-invalid` is used 0 times; `aria-describedby` in 2 files. The banner has `role="alert"`
for warning/error, which is good, but the field messages are plain `div`s.
Why it hurts: a screen-reader user hears "Saved. Some required fields ..." and then cannot find them.
Direction: the shared field-message component sets `aria-invalid` and `aria-describedby` itself.
Shared by: about 174 screens.

### IS-18 The banner is at the top, the Save button at the bottom
Screen(s): `status-banner` first in the card (e.g. identification `:31`), `form-actions` last | Kind: UX / UI | Severity: Medium |
What the user sees: press Save at the bottom of a long screen; the answer ("Saved" for 3 seconds, or the amber list)
appears at the top, out of view.
Why it hurts: the user sees nothing happen and presses Save again; a 3-second "Saved" is missed entirely.
Direction: show the save result next to the Save button (and keep a persistent "All changes saved at 14:32" line there).
Shared by: 153 screens. (Other reviewers may also list this; here it matters because the amber list is the only save-time
issue channel.)

### IS-19 Messages are written for tax people
Screen(s): flag texts in 358 Java files | Kind: Language | Severity: **High** |
What the user sees: 73% name a form or schedule number, 41% a line number, 29% cite a section / publication / notice.
Examples (quoted): "The election out applies to a whole class of property (Instructions for Form 4562, Election out), so
either claim it for all of the 5-year property or untick it for all of it." - "...so community income is not split between
the two returns (Pub. 555)." - "...the code is structurally about reclassifying part of the 1099 amount as W-2 wages." -
"The IRS would catch the gap via a CP-2000 document-matching notice". Some use capitals for stress: "REPLACE the original
W-2 entry", "you did NOT receive", "applies ONLY when you received BOTH".
Why it hurts: the brief's reader does not know what Form 4562, CP-2000 or Pub. 555 is. The first sentence often states the
rule, not what the user should do.
Direction: every message gets the same four parts, in this order and separately stored: (1) what is wrong, in one short
plain sentence; (2) what to do (one to three choices, each a button where possible); (3) why it matters (what happens to
the tax / refund / filing if ignored); (4) "IRS reference" tucked behind a "More" link. Form numbers only with their name.
Shared by: about 876 raise sites.

### IS-20 Messages are too long for a list and have no short title
Screen(s): flag model (one `message` string) | Kind: Language / UX | Severity: **High** |
What the user sees: median about 280 characters (4 lines in the checklist row), 98 over 500, 22 over 800, two over 1,200
with numbered choices "(1) ... (2) ... (3) ... (4) ..." run together in one paragraph.
Why it hurts: a list of 8 such rows is a page of dense text; nothing can be scanned. The numbered choices inside cannot be
clicked.
Direction: split into `title` (max about 60 characters), `whatToDo`, `why`, `reference`; lists show the title only and
expand on click.
Shared by: all flags (only 25 are short enough as they are).

### IS-21 Order and grouping of the list follow the code, not the user
Screen(s): `form-your-checklist.component.ts:445` ("Must-fix first, then notes, keeping the server's order") | Kind: UX |
Severity: Medium |
What the user sees: within each of the two levels the rows come in the order the compute happened to raise them. No grouping
by person, by screen, by topic; no count; no filter; three messages for the same screen are not next to each other.
Why it hurts: the user jumps between screens and back; cannot do "everything on this screen" in one visit.
Direction: group by level, then by person, then by screen in sidebar order; show counts in the headers; one visit per screen.
Shared by: all flags.

### IS-22 The list is per person tab but shows the whole household, and some rows have no button there
Screen(s): `linkFor` (`:411-442`) | Kind: UX / Consistency | Severity: Medium |
What the user sees: the same "Messages from your return" list on the Family Head, Spouse and each dependent tab. On a
dependent's tab a message about the household has **no button** ("On a dependent's tab only a message about a dependent
gets a button"). On the spouse tab, household messages jump to the other tab ("In: Family Head > Filing status").
Why it hurts: three copies of one list with different abilities; a row without a button looks like a dead end.
Direction: one Review place for the return (not per tab), each row labelled with whose it is.
Shared by: all flags; 13 codes have no button anywhere by design and 3 by omission (`FORM_8862_*`, `EIC_TIEBREAKER_LOST`,
`DEPENDENT_TIEBREAKER_LOST`).

### IS-23 A conflict has two ends but one link
Screen(s): `TaxReturnFlag.formId` (single), e.g. `FILING_STATUS_UNMARRIED_WITH_SPOUSE` | Kind: UX | Severity: Medium |
What the user sees: "Remove the spouse, or change the answer and filing status on the Filing status form." - one button
(Filing status). The other fix (remove the spouse) has none.
Why it hurts: the product nudges the user toward one of two legitimate fixes simply because only one can be linked.
Direction: an issue may carry several targets, each with its own button text ("Change filing status", "Remove spouse"),
and for conflicts show both answers side by side in the issue itself.
Shared by: at least the 20 filing-status / head-of-household codes, plus every "answered No but entries exist" check.

### IS-24 Row / entry identity is inside the sentence only
Screen(s): 247 raise sites with `formId`, 10 with `dependentId`; none with an entry id | Kind: UX | Severity: Medium |
What the user sees: "Business property sales, sale 3: "AMT depreciation" is blank ...", "Child 2's adoption is final, but
...", "On Acme Corp, box 2 ...". The button opens the screen / the statement type.
Why it hurts: with many rows (sales, assets, W-2s) the user counts rows by hand. "Child 2" is a position, not a name.
Direction: the flag carries the entry id; the screen opens on that entry / expands that row; messages use names, not
positions.
Shared by: every per-row flag (assets 34 codes, like-kind 45, capital 45, statements about 69 targets).

### IS-25 Amounts are in the text but never as data, and no issue says what it costs
Screen(s): `FlagAmounts.java`; 454 raise sites | Kind: UX | Severity: Medium |
What the user sees: "$1,500 of the adoption credit ..." inside a sentence. No issue says "fixing this would change your
refund by about $X" or "ignoring this leaves $X of withholding out".
Why it hurts: the user cannot rank what to look at first; an ordinary filer cares about "how much".
Direction: optional structured `amount` and, where cheap to know, `effect` ("refund lower by about $420 if left"). Sort
"Check" items by effect.
Shared by: about 38% of raise sites have an amount available.

### IS-26 "Looks wrong" checks exist for only four statement types, and are the quietest messages in the product
Screen(s): `statement-box-checks.ts` (Form W-2, W-2G, 1099-R, 1099-DIV; 4 screens) | Kind: Trust | Severity: **High** |
What the user sees: case C. For every other statement (1099-INT, 1099-B, 1099-NEC, SSA-1099, 1098, K-1 ...) no
plausibility check on the screen: withholding larger than the income, a part larger than its total, an amount with two
extra digits, a year that is not this year, the same statement entered twice (only W-2 EIN duplicates are flagged, as a
Note).
Why it hurts: statement boxes are where typing and machine-reading errors happen, and where one wrong digit moves the
refund by thousands. These are the errors the IRS matches by computer.
Direction: a small common set of box checks per statement type (part <= total, withholding <= income, duplicate statement,
unusual size vs the others) at the "Check" level, shown on the statement screen and in Review.
Shared by: about 50 statement types without checks.

### IS-27 Read-from-upload data cannot be checked against the document
Screen(s): `directives/statement-form.directive.ts` (`extractedFromUpload`), `service/document-extraction.service.ts`,
`GenericFieldMapper.java` (certainty scores stay on the server) | Kind: Trust / UX | Severity: **High** |
What the user sees (from code): after an upload the boxes are filled. No picture of the uploaded page beside them, no mark
on boxes the reader was unsure about, no mark on boxes the reader left empty, no "you changed this from what we read".
Why it hurts: the user must hold the paper next to the screen and compare every box, or (more likely) trusts everything.
Direction: section 5.5.
Shared by: all uploadable statement types (42 per project notes).

### IS-28 A hard stop leaves the user with no return, no figures and no way to ask for help on that item
Screen(s): `TaxReturnComputeRunner.java:69-80`; alert `app.topbar.ts:261-266` | Kind: UX / Trust | Severity: Medium |
What the user sees: "We can't generate your return until ... are fixed". No draft figures. No "I think this is a mistake"
path. No reference to quote to support (codes are never shown; the Support dialog is elsewhere and knows nothing about it).
Why it hurts: 125+ rules written by developers will sometimes be wrong for a real, unusual filer. Today that user is
locked out completely.
Direction: (a) still compute and show a clearly marked draft ("Not ready to file - 1 item to fix") so the user can see
figures - the block belongs on **filing / printing a final copy**, not on seeing numbers (owner decision, section 6);
(b) a "Get help with this" link on each item that opens Support pre-filled with the item's code and text.
Shared by: about 125 non-overrideable codes.

### IS-29 Nothing stops printing or (later) filing a return that was computed over accepted stops
Screen(s): `utils/print-tax-form.ts`, `pure-pdf-preview.component.ts` (no flag check found) | Kind: Trust | Severity: Medium |
What the user sees: after "Compute anyway", every return form prints normally, without any mark or cover note.
Why it hurts: the printed / zipped return looks final. With e-file coming, there must be one gate where accepted items are
re-read.
Direction: a "Before you file" step that lists accepted items and notes that require action (attachments), and a "Draft -
not for filing" mark on prints while Must-fix items are open.
Shared by: all return forms.

### IS-30 The scenario pre-check and the flag check are two dialogs in a row with the same button name
Screen(s): `scenario-warnings-dialog.component.ts:34`, `app.topbar.ts:272` | Kind: UX / Consistency | Severity: Medium |
What the user sees: "Before we compute ... [Compute anyway] [Go to Your checklist]" and then, possibly, "Items to review
... [Review first] [Compute anyway]". Primary/secondary order is reversed between the two; the first is a custom dialog
(36rem, amber cards), the second a PrimeNG confirm (32rem, plain text). Headings: "Before we compute" / "Items to review" /
"Fix these items first" / "Your return was not computed".
Why it hurts: two interruptions for one click; inconsistent looks; "Compute anyway" twice.
Direction: one result, one place (Review), where "nothing entered for a ticked scenario" is just another "Check" item.
Shared by: every compute.

### IS-31 The checklist check costs a full compute and can be refused
Screen(s): `TaxReturnResource.java:119-162`; `form-your-checklist.component.ts:170` | Kind: UX | Severity: Low |
What the user sees: "Checking your return..." each time the checklist opens; with another tab computing: a busy message
or "We couldn't check your return right now. Try again later." with no retry button.
Why it hurts: the only issue list can be empty for technical reasons, without a way to retry.
Direction: keep the last result with its time ("Checked 2 minutes ago - Check again"); background refresh after saves.
Shared by: all flags.

### IS-32 Saved flags lose their links
Screen(s): `entity/TaxReturnFlag.java` (no `formId`, `dependentId`, `owner` columns) | Kind: Consistency | Severity: Low
(today) / Medium (for any design that reads saved issues) |
What the user sees: nothing today, because the checklist always recomputes. But a Review place that shows the issues of the
**saved** return (fast, no recompute) would have no screen for 228 codes that rely on the backend's `formId`.
Direction: save the whole issue (targets, level, acknowledgment) with the return.
Shared by: 228 codes.

### IS-33 Wording of severity and actions drifts
Screen(s): checklist, dialogs, banners | Kind: Language / Consistency | Severity: Low |
What the user sees: "Must fix" / "Note" (checklist pills); "Fix" / "Review" / "Finish" / "Start" / "Enter" / "View"
(buttons); "Items to review" (for items that block); "need review before computing" vs "Fix these items first";
"Still needed:" vs "Some required fields are not completed yet:" vs "Not entered:"; "flags" leaks into user text:
"Please review the flags before computing the tax return." (`tax-return.service.ts:496, 553, 615` - set as the service error text; it can reach the user through the
compute-error dialog and the comparison panel, which show that text; not confirmed live).
Why it hurts: the user cannot build a vocabulary. "Flags" is developer language.
Direction: one word list (section 5.1) used everywhere.
Shared by: all surfaces.

### IS-34 The non-overrideable list is kept by hand and partly out of step
Screen(s): `NonOverrideableFlags.java` | Kind: Trust (maintenance) | Severity: Low |
What I saw: 163 codes in the set; 11 not raised anywhere I could find by text search (`FORM_7207_*` x2, `FORM_8933_*` x5,
`FUEL_TAX_CREDIT_*` x2, `OTHER_INCOME_UNEMPLOYMENT_LARGE_REPAYMENT_OUT_OF_SCOPE_*` x2). And things an ordinary person would
call unskippable - no date of birth, a dependent with no SSN (`DEPENDENT_IDENTITY_INCOMPLETE`) - are skippable.
Why it hurts: the level of a rule lives in a second file far from the rule; easy to forget; the user-facing meaning
("can I continue?") is decided by omission.
Direction: the level is part of the issue where it is raised (one of four values, section 5.1); a test fails for an issue
without a level, a title or a target.
Shared by: all blocking codes.

---

## 4. Missing

Things that do not exist at all today (not "exist but weak"):

1. A place called Review (or similar) for the whole return, reachable from everywhere, with a count.
2. Marks in the navigation (per screen, per section, per person).
3. A screen-level issue summary fed by the real checks (only the hand-kept required-field list on about 10 screens).
4. Landing on a field from an issue; highlight; the explanation beside the field.
5. "Next issue" stepping.
6. Automatic re-check after a fix; a visible "checked at" time.
7. Per-item accept ("continue with this as it is"), with reason, record, mark, list and undo.
8. A "Before you file" gate that re-reads accepted items, attachments to send, and things only filing needs (signature
   PIN, bank details, prior-year AGI).
9. Any notion of IRS e-file rejections (business rules): neither pre-checks mapped to them, nor a way to show a rejection
   that comes back and lead the user to the fix.
10. The uploaded document beside the boxes; uncertainty marks; "changed from what was read".
11. Plausibility checks on most statements; duplicate-statement detection beyond W-2 EIN.
12. Year-over-year checks ("last year you had a Form 1099-INT from First Bank; none this year") although last year's 1040
    upload and 21 carryforward bridges exist.
13. Cost / effect of an issue in dollars.
14. "Get help with this item" to Support with the item attached.
15. A "Draft - not for filing" state for a return with open Must-fix items.
16. A way to dismiss a pure information note ("Got it") so it stops being shown.
17. A printable / downloadable list of issues and accepted items (for the user's records).
18. Tests that every issue has a title, level, target and plain-language text.

---

## 5. Design analysis - a complete model for issues

### 5.1 Taxonomy

Four levels. The first two are both "must fix" to the user but differ in whether the user may go on; keeping them apart is
the point of IS-5.

| Level | Word shown | Colour / icon | Meaning in plain words | May the user continue? |
|---|---|---|---|---|
| L1 | **Must fix** | red, stop sign | "We cannot make a correct return until this is changed." | No. Never. (Today's non-overrideable.) |
| L2 | **Fix or confirm** | red-orange, triangle | "This looks wrong or incomplete. Fix it, or tell us it is right." | Yes, per item, after confirming with the item's own sentence. (Today's overrideable blocking.) |
| L3 | **Check** | amber, eye / question mark | "This is unusual. Please look once." | Yes. Asking "Looks right" clears it. (Today: the risky part of "Note".) |
| L4 | **Good to know** | blue-grey, i | "Nothing to do now" or "something to do outside the app" (attach, keep, next year). | Yes. "Got it" hides it. Items that need an action outside the app (attach a statement) are collected again in "Before you file". |

Plus two things that are **not** issues and must not be mixed in:
- **Field format errors** (not a date, SSN with 8 digits, letters in an amount): shown at the field only; the value is kept;
  they never reach Review because the value cannot be saved as such / is saved as text and raises an L2 "not readable".
- **Completeness** (not started / incomplete / complete per screen): a status of the screen, shown in navigation and on
  the screen header. A missing required answer is an L2 issue ("Fix or confirm" is not possible - so required answers are
  simply L1 or L2 by rule below).

Rules for placing a flag (apply top to bottom, first match wins):

1. The return would be rejected by the IRS e-file system for it (identity, SSN, date of birth, duplicate dependent,
   arithmetic the IRS checks) -> **L1**.
2. The app's own answers contradict each other so that no correct return exists (single + spouse; statement belongs to
   nobody on the return) -> **L1**.
3. Continuing would silently drop income or withholding, or claim something the user's own answers rule out -> **L1**
   (this is today's rule 17).
4. A required answer is missing and the app would otherwise have to assume something that changes the tax -> **L2**,
   and the accept sentence says what will be assumed ("Continue and treat the cost as $0").
5. Something is allowed but rarely right, and a typing error would explain it (withholding > wages, part > total, an
   amount 100x last year's, two statements that look the same) -> **L3**.
6. The app decided something on the user's behalf (limited a deduction, chose a method, filled from a statement) and the
   user might want to know -> **L4**, or nothing at all if it is in the form's normal working.
7. Something to do outside the app (attach, keep records, file another form on paper, next year's carryover) -> **L4**
   with the tag "To do before filing" or "For next year".

Applying this to today's counts (estimate): L1 about 125 + a handful promoted (date of birth, dependent SSN); L2 about 210;
L3 perhaps 150-250 of today's "Notes" (the "check / enter / blank" family is about 316 raise sites); L4 the rest (about
500), of which roughly 87 are attach/keep and 65 carryforward. A good share of L4 could be removed from lists entirely and
shown only on the screen they concern.

How the three layers fit together:

```
 FIELD            one value            format, range             evaluated while typing / on leaving the field (browser)
   |                                                              shown: under the field
 SCREEN           answers on a screen  required, in-screen       evaluated on save (server; same engine as below, scoped)
   |              consistency                                     shown: screen summary + field + sidebar mark
 RETURN           all screens +        cross-screen conflicts,   evaluated after each save in the background,
                  statements           eligibility, limits,      and on "Review"
                                       plausibility               shown: Review + sidebar marks + the fields involved
 FILING           the finished return  IRS e-file rules,         evaluated on "Before you file"
                                       signature, bank, accepted  shown: Before-you-file list
                                       items
```

One engine, one list of issue objects; each surface is a filter of that list (by field, by screen, by person, all).

### 5.2 The issue object (words, not code)

Each issue has: a stable id; level (L1-L4); a short title (about 60 characters, plain); what to do (one to three actions,
each with a button label and a target); why it matters (one sentence; optional dollar effect); reference (IRS source,
hidden behind "More"); whose (Family Head / Spouse / a dependent by name / the return); one or more targets (screen,
section, field, entry or row); the values it was computed from (so a change can re-open an accepted item); state (open,
accepted, dismissed, cleared) with who/when/reason for accepted.

### 5.3 Where issues appear, and when they are evaluated

**(a) At the field**

```
  Date of birth *
  [ 13/45/1987      ]                                   <- red outline, value kept
  (x) This is not a date. Use month / day / year, for example 04/15/1987.
```
```
  Box 2  Federal income tax withheld
  [ 50,000.00 ]                                         <- amber outline
  (?) Check: this is more than box 1 (wages, $5,000.00).            [ Looks right ]
      Usually the tax withheld is much smaller than the wages.  More v
```
Rules: message directly under the field; red only for L1/L2 and format; amber for L3; never clear the value; the outline
stays until the issue is cleared or accepted; an accepted item shows a small grey "Accepted by you - Undo".
On frozen screens (statements, return forms) the outline is the only change inside the form; the text goes in a panel
beside or under the form, joined to the box by its box number.

**(b) On the screen - a summary at the top and the save result at the bottom**

```
+--------------------------------------------------------------------------------------+
| Capital gain / loss                                              (!) 2 to fix  (?) 1 |
+--------------------------------------------------------------------------------------+
| (!) 2 things to fix on this screen                                         Hide  ^   |
|     - Sale "100 sh ACME": the cost is blank                          [ Go to it ]    |
|     - You answered No to "Did you sell investments?" but 3 sales are entered [Go]    |
| (?) 1 thing to check                                                                 |
|     - Two sales look the same (same date, same amount)                [ Go to it ]   |
+--------------------------------------------------------------------------------------+
   ... questions ...

+--------------------------------------------------------------------------------------+
| < Prev                    Saved 14:32 - 2 things still to fix on this screen   Save  Next > |
+--------------------------------------------------------------------------------------+
```
The summary lists only this screen's issues (including return-level ones that have a target here). It replaces the
hand-kept "Some required fields are not completed yet" line and the 16 warning styles.

**(c) In the navigation**

```
 PERSONAL                    (!) 1
   Identification            (!)        <- red dot: must fix / fix or confirm
   Address                    v         <- tick: complete, nothing open
   Filing status              v
 INCOMES                     (?) 2
   Employment                 v
   Interest                  (?)        <- amber: something to check
   Capital gain / loss       (!) 2
   Rental income              o         <- hollow: started, not complete
 DEDUCTIONS                             <- nothing: not started / not relevant

 [ Family Head (!)3 ]  [ Spouse  v ]  [ Emma (?)1 ]          <- person tabs carry the roll-up
```
L4 never produces a mark. Marks use shape as well as colour (dot / tick / ring) for colour-blind users.

**(d) One Review place for the whole return**

```
+------------------------------------------------------------------------------------------------+
| Review your return                                   Checked just now   [ Check again ]         |
|  (!) 1 Must fix    (!) 2 Fix or confirm    (?) 3 Check    (i) 5 Good to know    v 2 Accepted     |
+------------------------------------------------------------------------------------------------+
| MUST FIX - your return cannot be finished until these are changed                               |
|  (!) A Form W-2 has a Social Security number that matches nobody on this return                 |
|      Form W-2 from Acme Corp - Family Head                                                      |
|      [ Open the Form W-2 ]   [ Remove this Form W-2 ]   Why?  v    Get help with this            |
|                                                                                                  |
| FIX OR CONFIRM - fix it, or tell us it is right                                                 |
|  (!) The cost is blank for 1 sale                              about $1,800 more tax if left    |
|      Capital gain / loss - sale "100 sh ACME"                                                   |
|      [ Enter the cost ]      [ Continue with a cost of $0 ... ]   Why?  v                       |
|  (!) Your date of birth is missing ...                                                          |
|                                                                                                  |
| CHECK - unusual, please look once                                                               |
|  (?) Tax withheld is larger than wages on the Form W-2 from Acme Corp                           |
|      [ Open the Form W-2 ]   [ Looks right ]                                                    |
|                                                                                                  |
| GOOD TO KNOW (5)                                                                   Show  v      |
| ACCEPTED BY YOU (2)                                                                Show  v      |
+------------------------------------------------------------------------------------------------+
|                                   [ Fix the first one > ]                                       |
+------------------------------------------------------------------------------------------------+
```
Order: level, then person, then screen in sidebar order; within L3 by dollar effect when known. One list for the return
(not one per tab), each row saying whose it is. "Good to know" and "Accepted" are closed by default.

**When checks run**

| Moment | What runs | Where the result shows |
|---|---|---|
| Typing / leaving a field | format only (browser) | the field |
| Save of a screen | that screen's rules (server) answer with the save | field, screen summary, Save bar, sidebar mark of this screen |
| Shortly after a save (background, debounced, one at a time per account) | the whole return | sidebar marks, Review count in the top bar, any open Review page |
| Opening Review / pressing "Check again" | the whole return, unless the last background result is current | Review |
| "Before you file" | the whole return + filing-only rules | Before-you-file list |

"Compute return" as a button can then disappear or become "View my return": the return is always as fresh as the last
background run, with a visible "Updated 14:32" / "Updating...".

### 5.4 The fix loop

```
 Review row  --click "Enter the cost"-->  Capital gain/loss opens
                                          - the right person tab is selected
                                          - the gated section is opened, the right sale row is expanded
                                          - the page scrolls so the field is in the upper third
                                          - the field has focus and a red outline
                                          - the issue text sits under the field (title, what to do, Why? v)
+--------------------------------------------------------------------------------------+
| Fixing 2 of 6    The cost is blank for 1 sale        [ < Previous ] [ Next issue > ] [ Back to Review ] |
+--------------------------------------------------------------------------------------+
   Sale: 100 sh ACME    Sold 03/04/2026    Proceeds 4,000.00
   Cost or other basis
   [               ]   <- focus, red outline
   (!) Enter what you paid for these shares. If you leave it blank we must treat it as $0
       and the whole $4,000 is taxed.   Why?  v
```
Then: the user types, the field saves (on leaving the field or on Save, see owner decision D4), the screen's rules answer
within the save, the outline turns into a green tick for two seconds, the strip says "Fixed - 4 left", and "Next issue"
is the highlighted button. No manual compute. If the fix created a new issue it joins the list and the strip says so.
"Next issue" visits issues in Review order, staying on a screen until its issues are done. Leaving the loop (sidebar
click) simply hides the strip; Review keeps the state.

What makes an issue "clear": the server re-check no longer returns its id. The UI never clears an issue by itself (HRB's
false "fixed" signal, their #180/#183, is exactly this mistake).

### 5.5 Override ("Continue as it is")

**Who may override what**
- L1: nobody, never. The row has no accept control; it has "Get help with this".
- L2: the filer, per item, through a small confirm that is specific to the item.
- L3: the filer, one click ("Looks right"), no confirm.
- L4: "Got it" hides it; nothing to override.
- Support staff never override on a user's behalf (self-filing product; the signature is the filer's).

**Wording of the acknowledgment (L2)** - built from the item, never a generic "Compute anyway":

```
+--------------------------------------------------------------------------+
| Continue without the cost?                                           [x] |
|                                                                          |
| You are leaving the cost blank for the sale "100 sh ACME".               |
| If you continue:                                                         |
|   - we will use a cost of $0                                             |
|   - the whole $4,000 will be taxed as profit (about $1,800 more tax)     |
|                                                                          |
| Why are you continuing? (optional)                                       |
| ( ) I do not have the records yet - I will come back                     |
| ( ) The cost really is $0                                                |
| ( ) Other: [                                   ]                         |
|                                                                          |
| [ ] I understand and want to continue with a cost of $0.                 |
|                                                                          |
|                          [ Go back and enter it ]   [ Continue as it is ]|
+--------------------------------------------------------------------------+
```
The safe button has focus; "Continue as it is" is enabled only when the box is ticked. Reason "I will come back" keeps the
item in a "Come back to" group and it returns as open at "Before you file"; the other reasons close it.

**Recorded**: item id, exact title and consequence text shown, the values at that time, reason, who, when, app version.
Kept with the return (and in the audit log) for as long as the return.

**Visual mark**: at the field: grey note "You chose to continue with $0 (10 Dec). Undo". Sidebar: no red dot, but a small
grey flag so it can be found. Review: in "Accepted by you". On return previews: nothing inside the frozen form; the wrapper
shows "This return includes 2 items you chose to continue with. See them".

**Comes back when**: any value the item was computed from changes (then: "Changed since you accepted it"), or tax year
changes, or the reason was "come back".

**Undo**: "Undo" on the mark or in Review -> the item is open again. Nothing else changes.

**List before filing**:

```
 Before you file
  1. Things you chose to continue with (2)         [ Review each ]   <- must be re-confirmed with one tick each
  2. To send with your return (1)                  Attach: statement for the bonus depreciation election  [How]
  3. To keep with your records (3)
  4. For next year (2)                             $1,200 adoption credit carries to 2027
  5. Filing details                                bank account v   signature PIN (!)   last year's AGI (!)
```

**What an e-filed return may never override** (L1 by rule 1; the exact list must be built from the IRS's published
Modernized e-File business rules for the year - not done here): missing or malformed SSN/ITIN for filer, spouse or a
dependent; a name that does not go with the SSN at the IRS (cannot be pre-checked - comes back as a rejection); missing date
of birth; the same dependent or the filer already on another filed return (rejection only); missing identity PIN when the
IRS issued one (rejection only); wrong prior-year AGI / signature PIN (rejection only); totals that do not add up (the app
computes them, so should never happen); a required schedule missing; an employer or payer number that is not 9 digits on a
statement with withholding; filing status / spouse data combinations the schema does not accept. Two groups follow:
(1) things the app **can** check first -> L1 issues in "Before you file"; (2) things only the IRS can know -> shown after
submission as "The IRS did not accept your return", translated into the same issue object (title, what to do, target
field), entering the same fix loop, then "Send again". A paper-filed return has no such machine check, so the owner must
decide whether "print and mail" may pass with fewer L1 items (decision D3).

### 5.6 Correcting statement data read from an upload

```
+------------------------------------------+---------------------------------------------------+
|  Your uploaded Form W-2 (page 1 of 1)    |  Form W-2 - Acme Corp                 (?) 2 to check |
|  [zoom -] [zoom +] [rotate] [replace]    |                                                   |
|                                          |   1 Wages            [ 52,000.00 ]                |
|   +--------------------------------+     |   2 Fed. tax w/h     [  5,000.00 ]  (?) not sure  |
|   |  1 Wages        2 Fed tax     |     |      We read "5,000.00" but the print is faint.   |
|   |  52,000.00     [5,000.00]<====|=====|=>    [ It is right ]  or type the right amount     |
|   |  3 SS wages     4 SS tax      |     |   3 SS wages         [ 52,000.00 ]                |
|   |  ...                           |     |   12a Code [  ] Amount [        ]  (?) not read   |
|   +--------------------------------+     |      We could not read box 12. Look at the left.  |
|                                          |                                                   |
|                                          |  [ < Previous box to check ]  [ Next box to check > ] |
+------------------------------------------+---------------------------------------------------+
|  Read from your upload: 21 boxes.  To check: 2.  Changed by you: 0.        [ Looks right - save ] |
+----------------------------------------------------------------------------------------------+
```
Points:
- The statement layout (right) stays the frozen IRS look; only outlines and the side text are added around it.
- Clicking a box highlights where it was read on the page, and the other way round.
- Three marks: "not sure" (reader's certainty under a threshold - the scores exist on the server today and are thrown
  away), "not read" (a box the form has but the reader returned nothing for), "changed by you" (differs from what was
  read; hover shows the read value; one click restores it).
- "Next box to check" steps only through marked boxes - the same stepping idea as the fix loop.
- At 1366 px the two panes fit only if the form scales; otherwise a toggle "Document / Form" with the highlighted strip of
  the document shown above the focused box.
- Needs the uploaded file to be kept (at least until the return is filed) - a storage and privacy decision (D7).
- The plausibility checks of IS-26 run right after reading, so a mis-read digit shows up here, not at the end.

### 5.7 How others do it

| Product | What they do | Source / certainty |
|---|---|---|
| TurboTax (desktop 2024) | Entry is permissive (bad SSN, part > total accepted). At the end "Smart Check": "We found 5 areas on your federal return where we'll need to review your entries. We'll handle them one at a time." Each "Check This Entry" screen shows the message, **only the offending field** as an editable box, and a live snippet of the real form scrolled to it; then "Run Smart Check Again". Section hubs show "Needs review" per topic. Forms mode shows a red "!" per form and an Errors bar with up/down. | **Verified** in the project's own study `ux-research/turbotax-2024/ux-findings.md` section 6 (screens #193-#201, #107-#109, #137). Weak points seen there: messages in form jargon ("Virtual Currency No Chbx"), questions skipped earlier come back as errors, "Needs review" in green. |
| TurboTax (online) | "Needs review" marks that sometimes do not clear even when the final check finds nothing; staff advise to rely on the final check; "Needs review" itself does not stop e-filing. | **Community posts only** (Intuit community threads), not an official description. Useful as a warning: a mark that does not clear destroys trust. |
| H&R Block (desktop 2025) | Five levels: modal alert for format; a native message box for an unanswered yes/no; a **micro-interview** that asks for each missing fact on its own screen; **correction screens** that show only the two conflicting fields with a plain explanation; and "Accuracy Review" at the end with **two tiers** - red "Issues - Address these items before filing your return." and orange "Data Verification - Review these items before filing. Some are just reminders, but others require action." Each item: "Issue 1 of 2", text, Location, Back / Next, and the real worksheet below with the cell painted red or yellow; fix in place; re-runs itself; "You don't have to clear these verifications."; SHOW LIST gives a printable list with Go To. | **Verified** in `ux-research/hrblock-2025/ux-findings.md` section 7 (#178-#186, #026-#032, #070). Weak points seen: modal alerts; over-limit values silently capped; a date cell that lost its red mark while still empty (false "fixed"). |
| FreeTaxUSA | In the filing steps a "Let's double-check your return info" screen lists alerts; **yellow** = cautions that may be left, **red** = must be fixed; yellow does not stop filing. | **Partly verified**: from FreeTaxUSA's own community knowledge-base articles and forum threads (links below), not from using the product. The exact screen layout and whether alerts link to the field are **inferred / unknown**. |
| Professional software (UltraTax etc.) | "Diagnostics": e-file diagnostics must be cleared before the return can be sent; rejections come back with the IRS rule number and are fixed in the data, then re-sent. | Vendor help pages (Thomson Reuters). Supports the rule "IRS e-file rejections can only be fixed, never overridden". |

What all share: two visible tiers at the end (must / should), stepping one item at a time, showing the real form with the
cell marked, re-running after fixes. What none of the consumer products do well: tell the user **while they work** in a
calm way, remember accepted items with a reason, or put marks in the navigation that reliably clear. That is the room for
TaxBeans to be better, and the project already has two assets the others lack in this form: verified pure-HTML return
previews (for "show me the line this affects") and 99% screen-level mapping of every issue.

Web sources used for the non-verified rows:
- https://community.freetaxusa.com/kb/articles/32-tip-4-for-easy-tax-prep-review
- https://community.freetaxusa.com/kb/articles/20-tips-for-preparing-your-taxes-easily
- https://community.freetaxusa.com/discussion/comment/7677
- https://ttlc.intuit.com/community/taxes/discussion/need-review-won-t-go-away/00/3434525
- https://ttlc.intuit.com/community/taxes/discussion/smart-check-error-indicated-but-not-possible-to-correct/00/3834969
- https://www.thomsonreuters.com/en-us/help/ultratax-cs/e-file/troubleshooting-e-file-mef-rejections
- https://www.taxslayerpro.com/blog/post/common-irs-error-reject-codes-and-suggested-solutions

### 5.8 Three alternative designs

**Design A - "Better end check" (smallest change)**
Keep today's rhythm (work, then compute). Replace the two modals by a Review page (5.3 d) that opens when compute finds
anything; four levels; rows with buttons to the screen; per-item accept with record; "Accepted" list; "Check again".
No field targeting, no sidebar marks, no background checks.
- For: cheap; uses what exists (99% screen links, `nonOverrideable`, the checklist row layout, the compute-all job).
  Fixes IS-2, 3, 5, 6, 7, 8, 9, 10, 21, 22, 30.
- Against: still late (IS-1), still lands at the top of a long screen (IS-4), still no feedback after a fix (IS-12), no
  navigation marks (IS-11). The user experience remains "finish, then get a list".

**Design B - "Always-on, in place" (recommended target)**
Everything in 5.3-5.6: issue objects with field targets; checks on save for the screen and in the background for the
return; marks in the sidebar; screen summary; Review; fix loop with stepping; per-item accept; Before-you-file.
- For: fixes every finding; matches the owner's "save the user's time; never confuse"; Review becomes a short confirmation
  because most things were fixed where they arose.
- Against: the largest piece of work. Needs (1) a target on each of about 1,130 issues - a long but mechanical pass, like
  the 2026-10-13 pass that built `flag-form-links.ts`; (2) splitting about 1,195 message strings into title / do / why /
  reference - writing work, the biggest cost, and it must be done by someone who can write for non-tax people; (3) a
  cheap enough background compute (today one `prepare()` per return and one calculation at a time per account - see cost
  notes); (4) a shared field-message / summary component rolled over about 174 screens.

**Design C - "Guided end interview" (HRB / TurboTax style)**
No marks while working. At the end, a wizard: one issue per page, showing only the fields involved (for a conflict: both
answers side by side), with the form-line preview below; Back / Next; then a summary.
- For: very calm for the non-expert - one question at a time, no long list, no need to find anything; conflicts are
  shown properly (both ends); needs no navigation redesign.
- Against: each issue needs its own mini-screen that can edit fields belonging to other screens (today each screen owns
  its own load/save and the load-lock; editing a field from outside its screen is new machinery); still late; a user with
  25 items clicks through 25 pages; duplicates the editing UI.

**Recommendation**: build **A first, shaped so that it grows into B**, and borrow from C only the conflict card
(both answers side by side inside the Review row, each with its own button). Order:
1. Issue object on the server with level (4 values), title, targets (screen today; field later), state. Old flags map in
   automatically: `nonOverrideable` -> L1, blocking -> L2, the rest -> L4; then hand-promote the "check" family to L3.
2. Review page + top-bar count, replacing both modals and the checklist's fourth group. Per-item accept with record.
3. Save answers with this screen's issues -> screen summary and Save-bar line on every screen (replaces
   `personal-requirements.ts` and the hand mirrors).
4. Sidebar marks from the last known issue list.
5. Background re-check after saves; "Compute return" turns into "updated at".
6. Field targets + landing + stepping, screen family by screen family, busiest first (deductions, capital, like-kind,
   other incomes, assets, filing status = about 258 codes, a quarter of all).
7. Statement review pane (5.6) and plausibility checks.
8. Before-you-file with the e-file rule list.
Message rewriting (title / do / why) runs alongside from step 2, L1 and L2 first (about 339), because those are the ones a
user must understand.

**What in today's code makes this cheap**
- Every flag already has a stable code and 99% already map to a screen (`flag-form-links.ts`, backend `formId`).
- `nonOverrideable` is already sent on each flag; the two blocking tiers exist on the server.
- `owner` / `dependentId` and the whole "whose tab" logic exist (`linkFor`), including spouse and dependent copies.
- `GET /api/tax-return/flags` already produces the full list without saving a return.
- Compute already runs as a background job with status polling (`compute-all/{jobId}`), and one-at-a-time per account.
- The scenario pre-check already records "what was shown and what was chosen" - the pattern for accept records.
- Every personal screen already has the same bar (`form-actions`), the same banner slot (`status-banner`) and registers
  with `UnsavedChangesService` and `LoadFailureService` - three single places to add a summary, a save result and a
  "came from an issue" hook.
- `FormNavigationService.openForPerson / openForDependent` already switch tabs and screens; they need one more argument
  (target field).
- Sidebar items already have stable `data-form-id`s; a mark is one more span fed by a map formId -> worst level.
- Return previews are pure HTML with known field names - "show the line this changes" is possible.
- Azure reading already returns certainty per field on the server.

**What makes it expensive**
- No field ids are shared between server and browser. Screens are about 174 hand-written templates with their own models
  (`model.x`, `getField('x')`), no common field registry; "scroll to field X and outline it" needs each field to carry a
  stable anchor. This is the single biggest structural gap.
- Messages are single strings built by concatenation in 358 files; many embed names, amounts and choices mid-sentence.
- `tax_return_flag` has no place for targets or state; needs new columns / a new table and the accept record.
- A whole-return check is a full `prepare()` (plus the spouse and each dependent return). Running it after every save needs
  either speed, or debouncing plus "checking..." states; and the "one calculation per account" rule (429) means a
  background check can collide with the user's own compute - it must yield.
- `TaxReturnComputeService` is near the JVM constant-pool limit (project memory); adding four strings per flag in that
  class is not possible - texts must move out to resource files (which also helps the rewriting).
- About 41 screens have their own warning CSS and about 10 have their own client-side copies of server rules to remove.
- The uploaded file is not kept; side-by-side review needs storage, retention rules and deletion with the account.
- Statement and return-form layouts are frozen: marks may only be outlines on existing boxes plus text outside the form.
- E2E tests pin dialog texts ("Items to review", "Compute anyway") and `data-flag-code` rows; they will need to move.

---

## 6. Open decisions for the owner

Each in plain words with a small example.

**D1 - May the user see numbers while a "Must fix" is open?**
Today: no return at all until every hard stop is fixed. Option: always show a draft with a clear "Not ready to file" mark,
and stop only printing-as-final and filing.
Example: Maria's W-2 has a typo in the SSN. Today she sees no refund figure and no forms until she finds it. With the
option she sees "Draft - refund about $1,240 - 1 thing to fix before you can file".
Trade: drafts help people keep going and judge issues; risk is someone treating a draft as final (so prints must be marked).

**D2 - Is a missing date of birth (or a dependent without SSN) a hard stop?**
Today both can be skipped with "Compute anyway". Under the proposed rules they become "Must fix" because the IRS e-file
system rejects them and because age drives the standard deduction and credits.
Example: John leaves his birth date empty and presses "Compute anyway": the app cannot know he is 67 and gives him the
smaller deduction.

**D3 - Should "print and mail" be allowed with items that e-file would reject?**
Example: a dependent's SSN is applied for but not yet issued. E-file would reject; on paper the filer may write "applied
for" in some cases. Either the app allows a paper path with fewer hard stops, or it keeps one rule set for both.

**D4 - When is an answer saved: only on the Save button (today), or as soon as the user leaves a field?**
The fix loop ("fix -> the issue clears by itself") is smoothest with saving on leaving the field. Today every screen has a
Save button and an "unsaved changes" dialog.
Example: with save-on-leave, typing the missing cost and pressing Tab makes the red mark turn green. With Save-only, the
user types, then must press Save, then sees it clear.
Trade: save-on-leave removes the "Leave without saving?" dialog entirely but changes all screens.

**D5 - Does the "Compute return" button stay?**
If the return is re-checked in the background after each save, the button has no job except "show me". It could become
"View my return" with "Updated 14:32" beside it.
Example: today a user edits a W-2, opens Form 1040 and sees old numbers with a banner telling them to press Compute. With
background updates the numbers are simply current (or say "Updating...").

**D6 - Must the user give a reason when continuing past a "Fix or confirm" item?**
Options: no reason; optional reason (recommended); required reason.
Example: "Continue with a cost of $0" - optional pick: "I don't have the records yet" (then we remind before filing) or
"The cost really is $0" (then we stop asking).

**D7 - May the app keep the uploaded statement picture?**
Needed to show the document beside the boxes. Today (from code) the file is read and not kept.
Example: Maria uploads a phone photo of her W-2. To let her compare box 2 with the photo next week, the photo must be
stored (encrypted, deleted with her data, perhaps deleted after filing). Privacy text and storage cost follow.

**D8 - How loud should "Check" items be after a successful compute?**
Options: silent (today), a count in the top bar (recommended), or a page the user must pass.
Example: withholding larger than wages. Silent: user may file a wrong return. A must-pass page: safe but adds a step for
everyone who has a harmless "check".

**D9 - Should "Good to know" notes that need no action be shown in a list at all?**
About 500 of today's messages are information ("filled from Form 1098", "$1,200 carries to next year"). Option: show them
only on the screen they belong to and in a "Summary of your return" page, not in Review.
Example: a user with 2 real items and 14 notes sees "16 messages" today.

**D10 - One Review for the household, or one per person tab (today)?**
Example: on a joint return the spouse's missing birth date shows on the Family Head tab's checklist with a button that
jumps to the Spouse tab. One household Review with "Spouse - Identification" as the row label is simpler; per-tab lists
suit two people each doing "their" part.

**D11 - Who writes the plain-language texts, and is a short title per issue acceptable work?**
About 339 stops first, then about 780 others. This is writing, not programming.
Example: today "COMMUNITY_PROPERTY_STATE_UNANSWERED: Married filing separately with an address in a community property
state: the community-property question on the Filing status form is not answered, so community income is not split between
the two returns (Pub. 555)." Proposed title: "Answer the question about shared income in your state". What to do: "Open
Filing status and answer 'Did you live in a community property state?'". Why: "In some states a married couple's income
is shared half and half; without the answer we cannot divide it between your two returns."

**D12 - "Get help with this item": should a hard stop offer a direct line to support with the item attached?**
Example: a real, unusual case that a rule wrongly blocks. Without a way out the user is stuck and leaves the product.

---

## 7. Top 10

1. **IS-1** Problems are found only at compute - nothing while the user works.
2. **IS-4** Every link stops at the screen; 0 of about 1,130 issues point to a field (68 issues share one screen).
3. **IS-2 / IS-3** Stops arrive as a wall of text in a modal with no links; the clickable list is hidden in Get started step 4.
4. **IS-5** "Must fix" (cannot continue), "Must fix" (can continue) and "Note" (from "probably a typo" to "FYI") are not told apart.
5. **IS-6** 70% of issues (all advisory ones, including "withholding larger than wages") are silent after a successful compute.
6. **IS-7 / IS-8** Override is one click for everything, with no reason, no record of which items, no mark on the return, and it is asked again on every compute.
7. **IS-11 / IS-12** No status in the navigation; nothing clears after a fix without a manual re-run.
8. **IS-14 / IS-15** "Saved" in green on about 92 screens regardless of problems; the few on-screen checks are hand copies of server rules with different wording.
9. **IS-19 / IS-20** Messages are long (median about 280 characters, up to about 1,300) and written in tax language (73% name a form number, 29% cite a section or publication), with no short title.
10. **IS-26 / IS-27** Statement data - where typing and reading errors happen - has plausibility checks for 4 types only, and uploaded data cannot be compared with the document.

Severity count: High 15 (IS-1, 2, 3, 4, 5, 6, 7, 8, 11, 12, 14, 19, 20, 26, 27), Medium 15 (IS-9, 10, 13, 15, 16, 17, 18,
21, 22, 23, 24, 25, 28, 29, 30), Low 4 (IS-31, 32, 33, 34).

## 8. What I did not cover

- Nothing was seen live: no screenshots, no timings, no real dialog rendering at 1366 / 1440 / 1920. Dialog sizes and
  wrapping are from CSS values only.
- I did not read all 1,195 messages. Length and wording figures are from a script over the fixed text of each message;
  the level split for the proposed taxonomy (L3 vs L4) is an estimate from keyword families, not a per-message sort.
- Counts of distinct codes are approximate (15 raise sites use a variable for the code; helper methods that wrap
  `new TaxReturnFlag` were counted at the wrapper, so a few codes are undercounted).
- I did not trace each of the about 174 personal screens' own inline checks one by one; the class-name census (IS-13) and
  the "Saved" census (IS-14) are text searches.
- Statement screens: only the W-2 path was read in detail; the upload flow UI (file picker, progress, errors) belongs to
  another reviewer; whether the uploaded file is stored was judged from the absence of a storage call, not proven.
- The optimizer / EIC comparison panels and the separate-return (MFS) toggle panels were read only for how they show
  errors, not as features.
- The IRS e-file business-rule list was not read; section 5.5 names categories from general knowledge and vendor pages.
  The actual rule list for the filing year must be the source when the e-file step is designed.
- FreeTaxUSA and TurboTax Online descriptions rest on community posts; neither product was used.
- Admin / support side (what staff can see about a user's issues) was not examined.
- Accessibility was checked only by searching for attributes, not with a screen reader.
- No estimate of effort in days is given for the designs.
