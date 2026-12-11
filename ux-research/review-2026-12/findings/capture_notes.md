# Capture notes - screenshots and measured layout data (2026-12-10)

Reviewer: the browser reviewer. This file says what was captured, how to read it, what could not be captured, and what looked
broken while driving. It is not a findings file in the `### ID` format - the other reviewers judge; this gives them the material.

## Where everything is

| What | Where |
|---|---|
| Screenshots | `screens/<area>/<form-id>.<state>[.w1366|.w1920].png` - areas: `signed-out`, `shell`, `get-started`, `personal`, `statements`, `incomes`, `deductions`, `applications`, `tax-return`, `spouse`, `dependent`, `viewports` |
| Index of every screenshot | `screens/index.csv` (725 rows: form id, sidebar section, sidebar label, kind, person tab, viewport, state, file, height, controls, gates, console errors, notes) |
| Measured facts per screen/state | `data/metrics/<form-id>.<state>.json` (541 screen/state files) + `shell.*.json` / `signed-out.*.json` (119 dialog, bar, sidebar and sign-in measurements) |
| One row per screen/state | `data/metrics_summary.csv` (541 rows, 78 columns) |
| Deviations from the dominant pattern | `data/consistency_outliers.md` (headings, boxes, labels, gaps, buttons, palette, help, length, layout problems, the three screen kinds) |
| Every screen at 1366 wide: scrollbars, clipping, overlap | `data/overflow_1366.csv` (289 screen/states) |
| Scripts (rerunnable) | `capture/capture.cjs`, `shell.cjs`, `metrics.cjs`, `aggregate.cjs`, `common.cjs`; run logs `capture/run-*.log`; sidebar inventories `capture/inventory-{taxpayer,spouse,dependent}.json` |

File-name prefixes in `data/metrics/`: none = family-head tab (spouse ids end in `-spouse`); `dependent__` = dependent tab;
`draft__` = the new-dependent screen before saving; suffix `.w1366` / `.w1920` = other window sizes.

Reading a metrics JSON: `page` (scroll height, widths), `card`, `headings[]`, `sections[]`, `controls[]` (label, kind, x / xInContent,
y, w, h, radius, font, `vGapPrev` = gap to the previous control, `labelGap` = label-to-box gap, `labelPosition`), `gates[]` (Yes/No
questions and their answer), `help` (icons, notes with text and length), `buttons[]`, `actionsBar`, `styles` (distinct font sizes,
colours, radii, spacing values with counts), `distinct` (the same per control), `layoutIssues`, `messages` (visible errors/banners),
`labels` (longest, average), `meta.expansion` (what was clicked to expand). `y` is measured from the top of the scrolling content;
`xInContent` from the left edge of the content column.

## What was captured (counts)

- **724 PNG files, 182 MB.** 725 index rows (a screen with an expanded state has two rows).
- **Family-head tab, 1440x900 - every sidebar item (254):** Get started 5, Personal 6, Statements 51, Incomes 37, Deductions 33,
  Applications 9, Tax Return 113. Default state for all; **expanded state for all 85 personal input screens** (Personal, Incomes,
  Deductions, Applications). No capture failed.
- **Spouse tab:** 79 items that do not exist on the family-head tab (default); 17 of them are separate spouse components and
  also have an expanded state (address, identification, filing status, employment, tips, IRA, pension, ...).
- **Dependent tab:** all 12 dependent input screens default + expanded (2 Personal, 8 Incomes, 1 Deductions, 1 Applications),
  the dependent's Select statements + 51 statement screens; its Tax Return section is empty (no section shown);
  plus the new-dependent screen before saving (`draft__dependent`).
- **Shell and dialogs (57 at 1440, repeated at 1366x768 and 1920x1080):** default view, top bar, footer, person tabs (family
  head / spouse added / dependent draft / saved dependent), sidebar as loaded / all closed / each section open alone (full
  height) / all open / hidden, messages dialog, profile menu, Account, Payment, Support dialogs, help modal, unsaved-changes
  dialog, section Clear confirmation, remove-spouse confirmation, statement Delete confirmation, open dropdown, open date
  picker, focus ring, loading overlay, required-field message, Next button result, statement toolbar and entry picker,
  Form 1040 wrapper and "Show all fields", "Before we compute" scenario-warning dialog, Compute return (just clicked / running
  / finished), Your checklist and Form 1040 after a compute.
- **Signed-out (3 widths):** site root, sign-in, sign-in with a malformed email, sign-in focus ring, sign-up, sign-up with
  invalid values typed, verify-code opened by URL; the "Best on a larger screen" warning at 1000 px and 390 px wide.
- **Other widths:** 8 representative screens (Filing status, Identification, Employment, Standard or itemized deductions,
  Select tax scenarios, Form W-2, Form 1040, Your checklist) default + expanded at 1366x768 and 1920x1080 (`screens/viewports/`),
  and a measurement-only pass of all 254 screens plus the expanded state of the personal ones (289 screen/states) at 1366 wide.

### How "expanded" was produced
Up to 6 rounds of: every visible Yes/No radio group answered **Yes**, every visible unticked checkbox ticked, and (first 3
rounds) every "Add ..." button pressed once. Nothing was typed and nothing was saved; the screen was then left by reloading
the page. So "expanded" is the longest the screen gets from gates alone - dropdown-driven sections (e.g. a "type" select that
opens more questions) are NOT opened, and a list shows one item (sometimes two) rather than many. On Employment the first try
pressed a link-style "add a Form 4852" button that leaves the screen; such link buttons are excluded.

## State of the test account (what makes screens look populated)

- Identification (E2E Tester, SSN, date of birth, occupation), Address (1 Main St, Albany NY) and one Form W-2 ($1,000 wages)
  are saved. Everything else is empty: no filing status, no spouse, no dependents, no scenarios ticked, no statement selection.
- Because of the saved W-2, Employment shows "Forms W-2 on file: 1" and auto-answers its first question; the tab reads "E2E".
- **All 51 statement types were made to appear in the sidebar by faking the "Select statements" answer in the browser** (not
  saved). So in every screenshot the Statements section of the sidebar is long. The 5 Get started screens at 1440 were re-taken
  with the real selection (W-2 only). Still showing the fake 51-statement list: `get-started/your-checklist.with-4-scenarios`,
  `your-checklist.after-compute`, `tax-scenarios-select.with-4-ticked`, and `viewports/your-checklist.*`,
  `viewports/tax-scenarios-select.*` ("1 of 51 entered" there is not real).
- Statement screens other than W-2 show a blank entry. Opening a statement type with no entry makes the app create a blank
  one (a POST on open); that request was answered by the capture instead of the server.
- The 4 ticked scenarios in the "Before we compute" dialog were also faked in the browser.

## What was changed on the account - nothing left behind

Every write request was blocked in the browser except: the "last opened page" memory (`PUT /api/ui/last-page`), **Compute
return, clicked 3 times** (once per window size - the brief asked for it; it stores a computed return for an almost empty
account), and **one sample dependent ("Sample Child") added through the API for the dependent-tab capture and deleted again
right after** (`capture/sample-dependent.json`: removed, 0 dependents now). Checked afterwards: dependents `[]`, statement
selection `null`, scenarios `[]`, W-2 entry 183 still the only statement, spouse / filing status / employment still empty.
No reset or delete-user-data endpoint was called. Dev servers were not touched; no build was run.

## What could not be captured, and why

- **The real verify-code step** (code boxes, resend, "Confirm your phone"): reaching it needs a real sign-in / sign-up, which
  sends a code. Opening `/auth/verify-code` by URL just lands on sign-in. From code, not seen live.
- **Sign-in errors** (wrong password, locked, "Forgot password" sent): not triggered - they need real requests. With both
  fields empty the Sign in button cannot be clicked (disabled), so there is no empty-form message to capture.
- **Sign-up submitted**: not submitted (would create an account). Only typed-in validation is shown.
- **The Compute return result/blocking dialog and the warnings panel with content**: on this nearly empty account compute
  finished in about 5 s with **no dialog, no toast and no visible confirmation** (see `shell/compute.*`). The override /
  blocking-flags dialog needs an account with data that blocks. From code, not seen live.
- **Upload statement** (file picker, "Extracting...", extraction results) and **Save as PDF** output: not triggered.
- **Compare filing options** (the green button above Form 1040): seen, not pressed (it runs computes for a spouse that does
  not exist).
- **Tax-return forms with numbers in them**: all 113 are blank or near-blank (name/SSN/address only on Form 1040).
- **Personal screens with saved data, lists with many items, and sections opened by a dropdown choice.**
- **Support dashboard** (`/admin/support`), update banner, inactivity sign-out, MFS / head-of-household split panels with
  two returns, a second tax year (the year box has one option, 2026).
- **Dependent Tax Return forms**: the dependent tab has no Tax Return section until a dependent return exists.
- Hover states and tooltips; keyboard-only walk-through; screen reader output.

## Things that looked or measured wrong while driving (to be judged by the reviewers)

Seen = looked at in a screenshot; Measured = from the JSON only.

1. **Employment, second section "Chapter 11 bankruptcy" is styled differently from the first** (Seen, `incomes/employment-taxpayer.expanded.png`,
   `viewports/employment-taxpayer.expanded.w1366.png`): no bordered section box, question labels at 16 px next to 15.2 px ones in the section above, two money boxes
   only ~180 px wide and one of them sits on the same line as its label, a native date box instead of the app's date control,
   and the Yes/No row touches the next question (0 px gap). Its heading is `h4.section-title 16px rgb(0,0,0)` where 83 of 85
   screens use 15.7 px `rgb(15,23,42)`.
2. **Answered radio options look washed out** (Seen): on Employment the "Yes"/"No" option text is very pale next to a green
   filled circle; on Identification the same control is a small blue native radio with dark text. Two radio looks:
   native radio inputs on 14 screens, PrimeNG radio buttons on 65 (`consistency_outliers.md` section 3).
3. **Three different screen-title styles on personal screens** (Measured): 81 screens 21.6 px / `rgb(15,23,42)` with 21.6 px
   margins; Address and Identification 21.6 px / `rgb(17,17,17)` margins 0/4; Digital assets and Presidential election
   campaign 18.7 px / black. Statement screens: 45 at 21.6 px, 5 at 18.7 px black, 1 with no margins.
4. **Bottom buttons differ** (Measured): 79 personal screens have "Reset / Save"; 6 (the Personal section) have "Prev / Save /
   Next"; statement screens have one centred green "Save"; Get started has "Prev / Next" only.
5. **Sidebar length** (Seen + Measured): right after sign-in four sections are open (Get started, Personal, Statements, Tax
   Return). Tax Return alone is 113 links = 4,128 px (4.6 windows at 900 px high, 5.4 at 768). With every section open the
   sidebar is 254 links, 11,822 px. Each statement link shows its name twice ("Form 1095-B - Health Coverage" then "Health
   Coverage" underneath). The sidebar is a fixed 320 px at all three window widths (23% of a 1366 window).
6. **Screen length** (Measured): default state - 71 of 85 personal screens fit in one window, 4 are over two windows
   (Other tax items 3,005 px with 34 controls already showing; Standard or itemized deductions 2,036 px). Expanded - 52 of 85
   are over two windows, 11 over five, 1 over ten.
7. **Sign-up page does not fit a laptop window** (Measured + Seen): 1,031 px tall, so it scrolls at 1366x768 and 1440x900; it
   fits only at 1920x1080. Sign-in fits at all three.
8. **Compute return gives no visible result** (Seen): button shows "Computing..." for a few seconds, then nothing - no message,
   no toast, the screen stays where it was (`shell/compute.finished-no-dialog.png`).
9. **Save while offline/failed shows only plain text** (Seen, artificial - the capture blocked the request): "Unable to save
   right now." is black text on no background (`shell/state.save-attempt-employment.png`).
10. **Filing status: the required message appears but a save is still sent** (Measured): "Filing status is required." shows,
    and the screen also sent `PUT /api/personal/filing-status` (blocked by the capture). Matches the "save partial + warn" rule;
    worth checking the wording tells the user it WAS saved.
11. **Link button saves first** (Measured): pressing the link-style "add a Form 4852" on Employment sent a save of Employment
    before opening the other screen (console: "form-link: saving before opening the linked form failed" when the capture
    blocked it). The user is not told a save happens.
12. **Confirmation dialogs have one-word titles** (Measured): "Clear?", "Remove?", "Delete?" (512 px wide, red confirm button
    39 px high, radius 6 px) while Account / Payment / Support / Messages dialogs use 24 px titles, 45 px buttons, radius 8 px,
    and the unsaved-changes dialog uses a third look (17.6 px title, 40 px buttons, three choices Stay / Leave / Save).
13. **Help modal vs dialogs** (Measured): help modal 640 px wide, radius 12, title 16 px; app dialogs 512-576 px, radius 16,
    title 24 px.
14. **Horizontal scrollbars inside forms** (Measured): Form 1095-C at 1440 (form 1,040 px in a 989 px box); Schedule 8812 at
    1366 (958 in 919). No whole-page sideways scroll on any screen at 1366 or 1440; no personal screen has an element past the
    right edge or a text box under 80 px at 1366.
15. **Overlapping boxes on return forms** (Measured, not eyeballed): Form 4136 and Schedule A (Form 4136) 63 overlaps each,
    Form 8582 3, Form 1099-INT 1 - consecutive input boxes whose rectangles intersect.
16. **Cut-off dropdown text** (Measured): "Auto - the larger of standard or itemized" (Standard or itemized deductions),
    "The 48 states and DC (from the address)" (Premium tax credit), "Deposit account (savings, checking, time deposit)"
    (Form 8938) do not fit their select box.
17. **Spouse tab appears in the compute screenshots** although no spouse is saved (`shell/compute.*.png`). Cause not verified -
    it may be left over from the faked "I'm married" scenario earlier in the same session.
18. **Console errors on every screen** (Measured): Angular `NG0100 ExpressionChangedAfterItHasBeenChecked` on each page load -
    from the shell (tab label "Family Head" -> "E2E", 114 times) and the top bar (user name '' -> 'Ali', 34 times), plus about a dozen
    form components (Other incomes, Uncollected Social Security, Bond credit, Foreign tax credit, Investment interest, Premium
    tax credit, Suspended passive losses, Estimated tax payments, Income adjustments, Address spouse, ...). Dev-mode check,
    but the tab label visibly flips after load. `GET /api/profiles/me` returns 404 on every load for this test account.
    One dynamic-import failure for Form 5074 and one connection timeout were seen once each during the dependent run.
19. **"Best on a larger screen" warning** shows at 1000 px and 390 px wide with a "Continue anyway" button (`signed-out/mobile-warning.*`).

## The 15 longest screens by expanded height (family-head tab, 1440x900; window shows 809 px)

| # | Screen (sidebar label) | form id | default px | expanded px | windows | controls default -> expanded | Yes/No gates |
|---|---|---|---|---|---|---|---|
| 1 | Business income (Schedule C) | business-income-taxpayer | 856 | 8,709 | 10.8 | 1 -> 157 | 45 |
| 2 | Farm income (Schedule F) | farm-income-taxpayer | 856 | 7,143 | 8.8 | 1 -> 137 | 13 |
| 3 | Capital gain/loss | capital-gain-loss-taxpayer | 856 | 7,117 | 8.8 | 1 -> 91 | 32 |
| 4 | Standard or itemized deductions | standard-deductions-taxpayer | 2,036 | 6,675 | 8.3 | 12 -> 106 | 25 |
| 5 | Rental & royalty income | rental-income-taxpayer | 856 | 6,373 | 7.9 | 1 -> 86 | 18 |
| 6 | Pension withdrawals | pension-annuity-income-taxpayer | 856 | 5,842 | 7.2 | 1 -> 37 | 9 |
| 7 | Other tax items | 16-tax-taxpayer | 3,005 | 5,268 | 6.5 | 34 -> 72 | 14 |
| 8 | IRA income | ira-income-taxpayer | 856 | 5,012 | 6.2 | 1 -> 39 | 16 |
| 9 | Farm rental (Form 4835) | farm-rental-taxpayer | 856 | 4,530 | 5.6 | 1 -> 99 | 7 |
| 10 | Foreign assets (Form 8938) | form-8938 | 856 | 4,278 | 5.3 | 1 -> 75 | 12 |
| 11 | Education credits (Form 8863) | education-credits-taxpayer | 856 | 4,226 | 5.2 | 1 -> 66 | 21 |
| 12 | Depreciable assets (Form 4562) | depreciation-asset-taxpayer | 856 | 4,034 | 5.0 | 1 -> 58 | 9 |
| 13 | Child and dependent care | childcare-expenses | 856 | 3,942 | 4.9 | 1 -> 45 | 11 |
| 14 | Tips | tips-taxpayer | 856 | 3,718 | 4.6 | 1 -> 40 | 4 |
| 15 | Income adjustments | income-adjustments-taxpayer | 856 | 3,630 | 4.5 | 1 -> 33 | 12 sections, 2 gates |

856 px is the height of a one-question screen (the shell always adds 47 px below the window, so even an empty screen has a
short scrollbar). The next 25 are in `data/consistency_outliers.md` section 7. At 1366x768 the same screens need about 19%
more windows (681 px of content per window). Longest non-input screens: Select tax scenarios 6,121 px (106 cards), Your
checklist 1,165 px real / 4,176 px with 51 statements, Schedule K-1 (Form 1120-S) 1,876 px (longest statement).

## Limits of the measurements

- Label matching is by structure (`label[for]`, the label inside the same `.field`, a wrapping label, then aria-label /
  placeholder / name). On statement and return forms many boxes have no label element, so `label` is the field's technical
  name there; label gaps are meaningful on personal screens only.
- "Sections" = `section`, `fieldset`, `.section-group` elements; "questions" = `.field` blocks. A screen that builds questions
  with other class names under-counts (compare with `controls`).
- `vGapPrev` is in DOM order; side-by-side boxes are marked `sameRowAsPrev` with a horizontal gap instead.
- Colours, sizes and radii are computed values at 100% zoom in headless Chromium; fonts are the app's web fonts as loaded.
- The 1366 overflow pass expanded gates without pressing "Add ..." buttons, so its expanded heights are a little shorter
  than the 1440 ones.
