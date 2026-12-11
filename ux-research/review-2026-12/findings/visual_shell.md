# Visual pass - signed-out pages, shell, dialogs, Get started, Applications (VS)

Reviewer scope: what actually renders, from the captures in `screens/signed-out`, `screens/shell`, `screens/get-started`,
`screens/applications` and the matching `screens/viewports` shots, at 1440x900, 1366x768 and 1920x1080, with numbers from
`data/metrics/*.json`. No browser, no build, no app edits. Tall pages were sliced into `tiles/visual_shell/` (script `tile.py`).
Everything below was **seen in a screenshot** unless it says "from code" or "measured only".

Counts by severity: **High 9, Medium 24, Low 8** (41 findings).

Caution for whoever shares this folder: `screens/shell/dialog.account*.png` (3 files) show a real email address and phone
number in the Profile settings dialog. Blur or drop them before the material leaves the team.

---

## 0. Verification of items flagged from code in `shell_journey.md`

| Item (their ID) | Verdict from the screenshots | Evidence |
|---|---|---|
| Bell badge hard-coded "10" (SH-39) | **Confirmed.** A navy "10" bubble sits on the bell in every one of the signed-in captures, at all three widths, before and after compute. The Messages dialog it opens lists 10 **demo** messages (see VS-13). | `shell/topbar.png`, `dialog.messages.png`, `dialog.messages.after-compute.png` |
| Sidebar-bottom buttons with no action (SH-23) | **Confirmed present** and they look like the most solid items in the sidebar: 14px, weight 500, near-black `#111`, while the real links above are 12.8px grey. They are pinned to the bottom only when the list is short; with any long section open they scroll away to the very end (y = 11,800 px with all open). | `sidebar.all-sections-closed.png`, `sidebar.section-applications.png`, `person-tabs.dependent.png` |
| Year drop-down with one option (SH-39) | **Confirmed.** A 74x31 px pill "2026" with a chevron beside Compute return; metrics note "native select with one option". | `topbar.year-select.png` |
| Dead Privacy / Terms links - how they look (SH-2) | **Confirmed, and worse than the code suggests**: they are the darkest, largest text in the footer (16px, weight 500, `#111`), so they read as real links. The required tick "I agree to the Terms and Conditions" is plain 13.6px text with no link. See VS-9. | `signed-out/sign-up.png` |
| "Pay by card" demo form (SH-51) | **Not captured.** Only the "Enter code" tab of the Payment dialog was photographed. The "Pay by card" tab is visible as a tab label. See VS-22 for what was seen. | `dialog.payment.png` |
| Screen right after Compute return (SH-25, SH-28) | **Confirmed.** Before / during / after are pixel-identical except the button: `compute.finished-no-dialog.png` is the same file size as `compute.after.png` and shows the same Form 1040. During the run the whole page is blurred under a pill that says "Saving data...". **One correction to SH-25:** the result does appear in one more place - Applications > "Refund and amount owed" opens with "On the last computed return: you owe $38.00 (line 37), due April 15, 2027." See VS-15, VS-16. | `compute.just-clicked.png`, `compute.running.png`, `compute.finished-no-dialog.png`, `applications/refund-and-amount-owed-taxpayer.default.png` |
| Tab label "Family Head" (SH-20) | **Not visible in any capture** - the test account has a first name, so the tab reads "E2E". It does show for a moment on every page load: the console logged the label changing from 'Family Head' to 'E2E' 114 times (capture notes item 18). So a named user sees a flash of "Family Head"; an unnamed user sees it permanently (from code). | `screens/index.csv` notes column |
| Sidebar collapsed "shows the brand only" (SH-24) | **Not what renders.** Collapsed (72 px) shows a red "X", the seven section icons, and - because Tax Return is open - a column of 113 identical PDF icons with no labels (scroll height 4,394 px). See VS-20. | `sidebar.collapsed.png` |
| 1920: top bar capped at 1400 px (SH-37) | **Confirmed.** See VS-11. | `shell.default-view.w1920.png` |
| Sign-up below the fold at 1366 (SH-37) | **Confirmed**: page is 1,031 px tall. See VS-6. | `signed-out/sign-up.w1366.png` |

---

## A. First impression and brand (the name TaxBeans stays; everything else is open)

### VS-1 The logo says "TAX"; "BEANS" is a caption, and the mark is drawn two ways
Screen(s): all - `auth/auth-shell.component.ts:25-28`, `shell/shell.component.ts:312-315` | Kind: Trust / Consistency | Severity: Medium
What the user sees: "TA" in black and "X" in red at 40px, with "BEANS" underneath at 11.2px, grey `#7B8087`, wide letter-spacing.
On the sign-in page the X carries a small red **square** and the red is `#C70026`; in the sidebar the X carries a red **dot** and
the red is `#D92D20`. Collapsed, the sidebar shows only a red "X". The browser tab says "TaxBeans - Every bean counts"; that
line appears on no page.
Why it hurts: the product name is one word, but the eye reads "TAX" and stops - "BEANS" is at the size and contrast (3.98:1) of
a footnote. A lone red X is the universal sign for "wrong / close / error", which is an unlucky thing to put on a tax product
and is what remains when the sidebar is collapsed. Nothing in the mark, colours or pictures has anything to do with beans, so
the one memorable thing about the name is unused.
Suggested direction: one wordmark "TaxBeans" as a single word in one weight, with a small bean/coin shape as the icon (that
shape then serves as favicon, collapsed-sidebar mark and loading spinner). Keep red out of the logo.
How many screens share it: every screen (2 drawings of the mark).

### VS-2 Three accent colours compete; the green one is the component library's default, not a brand choice
Screen(s): all | Kind: Consistency / A11y | Severity: High
What the user sees:
- **Navy `#23305A`**: sidebar active section, active person tab, Compute return, Next, dialog primary buttons, "Create account".
- **Emerald `#10B981`** (the PrimeNG default): the "Sign in" button, focus border on every text box and select, selected
  radio ring, date-picker selected day, ticked scenario / statement card border, every in-text link on Applications and
  Prior-year carryovers ("Capital gain/loss ->", "Dependents ->", "Add another payment"), the statement toolbar ("Add another",
  "Upload statement"), the help pop-up's close "x" and "Close", the big "Compare filing options" and "Generate separate returns
  for both spouses" buttons, the (i) help icons on Personal screens.
- **Indigo `#3538CD`**: "choose a file", "Skip and enter my information", "Select tax scenarios" link, "In: Other incomes",
  the "Save" label, the warning triangle in confirm dialogs.
- Plus amber "Show all fields", red `#EF4444` confirm buttons, red `#C70026` "Not now" / message Delete, red `#D92D20` "Delete selected".
Why it hurts: the user cannot learn what colour means "press me". The most important button on the sign-in page is green and
small; the most important button in the app is navy; links are green on one screen and indigo on the next. Emerald text on
white measures **2.54:1** (minimum is 4.5:1), so every green link and the green "Add another" / "Upload statement" labels are
hard to read; white on the emerald buttons is the same 2.54:1.
Suggested direction: pick one action colour and one link colour (they can be the same), feed it into the component theme so
focus rings, radios and date picker follow, and keep green for "done / good news" only. For a US consumer finance product a
deep blue or deep green primary with one warm accent is the safe range; whatever is chosen must pass 4.5:1 as text on white.
How many screens share it: every screen.

### VS-3 The first page a visitor sees gives no reason to trust or to stay
Screen(s): `/` and `/auth/sign-in` (the root redirects to sign-in; `signed-out/landing-root.png` is byte-identical to `sign-in.png`) | Kind: Trust | Severity: High
What the user sees: left, a flat navy panel (580x774 px at 1440, 40% of the window) with "File your taxes with confidence"
at 48px and three lines of white text, decorated by one faint red diagonal stripe. Right, a white panel with the logo and a
two-box form that ends at y = 486; the 318 px below it are empty. Footer: "All Rights Reserved (c) 2026", "Privacy policy",
"Terms & conditions".
Why it hurts: for a site that will ask for a Social Security number, a bank account and last year's return there is no
company name, no address or contact, no price, no "how it works", no picture of the product, no statement about security or
about who can see the data, and no mention of the IRS. The hero sentence promises to "track filing progress" in a "secure
dashboard", neither of which exists (SH-1). The copyright line names nobody. There is no landing page at all.
Suggested direction: a real landing page (what it does, what it costs, 3 steps, who is behind it, how data is protected,
sample screenshot) with Sign in / Create account in its header; on the auth pages replace the empty navy block with 3 short
reassurances and a product picture.
How many screens share it: 3 signed-out pages.

### VS-4 Type: two display/body web fonts plus a third system font that slips into the navigation
Screen(s): all | Kind: UI / Consistency | Severity: Medium
What the user sees: headings in Sora (geometric, bold), body in DM Sans. But the sidebar links, sidebar section titles,
"Profile & preferences", the person tabs, "Add spouse / Add dependent / Delete selected" and the confirm-dialog buttons render
in a plain Arial-like face (by eye: the letterforms of "Presidential election campaign" in the sidebar differ from the same
words in the checklist row beside it, `shell.default-view.png`). Sizes in one window of `shell.default-view.png`: 24, 21.6,
16, 15.2, 14.4, 14.08, 14, 13.6, 13.12, 12.8, 12.48, 12, 11.52, 10.4 px.
Why it hurts: three type families and fourteen sizes in one view make the page look assembled from parts. Most navigation and
status text is 12.5-13.6 px, small for long sessions on a laptop.
Suggested direction: one family for interface text applied to buttons as well (buttons do not pick up the page font unless
told to), an optional second for the page title only, and a six-step size scale with 14-16 px for anything the user reads.
How many screens share it: every screen.

---

## B. Signed-out pages

### VS-5 Sign-in and sign-up are styled as two different products
Screen(s): `signed-out/sign-in.png` vs `signed-out/sign-up.png` | Kind: Consistency | Severity: Medium
What the user sees (measured):

| | Sign in | Sign up |
|---|---|---|
| Heading | "Sign in" 22.4px `#0F172A` | "Simple tax filing starts here" 30px `#111` |
| Intro text | 15.2px grey `#64748B` | 16px black |
| Label | 13.6px weight 600 grey `#475569` | 14px weight 500 black |
| Box | 520x40.8, radius 8, grey fill, **no border**, 14.4px text | 520x51, radius 12, 1px border `#E4E7EC`, 16px text |
| Label-to-box gap | 5.6 px | 6.4 px |
| Main button | 75x39 emerald, radius 6, weight 400, left-aligned | 520x45 navy, radius 8, weight 500, full width |
| Text links | 13.3px navy ("Forgot password?", "Create account") | 16px navy ("Sign in") |
Why it hurts: the two pages are one click apart at the moment the visitor decides whether the site is serious.
Suggested direction: one form style; the sign-up boxes (bordered, 16px text) are the better base, at 44 px high.
How many screens share it: 2 captured (+ the code screen, not captured).

### VS-6 Sign-up is taller than a laptop window; "Create account" is below the fold at 1366x768
Screen(s): `signed-out/sign-up.png`, `.w1366.png`, `.w1920.png` | Kind: UI | Severity: Medium
What the user sees: page height 1,031 px (1,054 with one error line). "Create account" sits at y = 800-846 and the terms tick
at y = 772: both off-screen in a 768 px window, and the footer with Privacy / Terms (y = 988) is off-screen at 900 too. The
whole page scrolls, including the navy panel. It fits only at 1920x1080.
Why it hurts: the visitor fills five boxes and sees no button. Height is spent on: logo block (y 80-130), 51 px boxes, 32 px
between rows, two 2-line hints, and 30 px outer padding top and bottom.
Suggested direction: 44 px boxes, 20 px row gap, put Password and Confirm side by side, drop Confirm in favour of a
show-password eye; target 700 px so it fits 768.
How many screens share it: 1.

### VS-7 Typed mistakes on sign-up are mostly silent
Screen(s): `signed-out/sign-up.invalid-values.png` (and `.w1366`, `.w1920`) | Kind: UX | Severity: Medium
What the user sees: with "not-an-email" as the email, a 3-character password, a different 3-character confirmation and "123"
as the phone, the only message is red 13.6px "Passwords don't match." under Confirm password. Nothing is said about the
email, the password being 3 of the required 10 characters, or the phone. "Create account" simply stays grey.
Why it hurts: a disabled button with no reason given is the commonest cause of abandoned sign-up forms. The one error that
does show pushes everything below it down 23 px.
Suggested direction: a message under each wrong box as soon as the user leaves it; a tick list for the password rule; reserve
the space so the page does not jump.
How many screens share it: 1.

### VS-8 On sign-in an untouched box turns red when clicked, and a wrong email shows nothing
Screen(s): `signed-out/sign-in.focus.png`, `sign-in.bad-email.png` | Kind: UI / UX | Severity: Low
What the user sees: clicking into the empty Email box gives it a red border and turns the placeholder "you@email.com" red.
Typing "not-an-email" and moving on leaves the box plain grey with no message; the Password box then shows a green focus
border. So red appears before any mistake, nothing appears after one, and focus is red in one box and green in the next.
Why it hurts: colour is used against its meaning.
Suggested direction: one neutral focus ring; red only with a message, only after the user leaves the box.
How many screens share it: 1.

### VS-9 The disabled "Sign in" button is nearly invisible, and the legal links look live
Screen(s): `signed-out/sign-in.png`, `sign-up.png` | Kind: Trust / A11y | Severity: High
What the user sees: (a) "Sign in" disabled = white text on washed-out mint, estimated 1.8:1; "Create account" disabled =
white on grey-lilac, estimated 3.2:1. (b) Footer "Privacy policy" and "Terms & conditions": 16px, weight 500, black - they
do nothing when clicked (SH-2). (c) "I agree to the Terms and Conditions" is plain text beside a 20 px tick box, 6 px above
the button and 16 px below the phone hint, in the smallest text of the form.
Why it hurts: the user must agree to terms that cannot be opened, on the page where trust is decided.
Suggested direction: real pages; the words "Terms" and "Privacy Policy" in the tick label are the links; disabled buttons
keep readable text.
How many screens share it: 3.

### VS-10 "Best on a larger screen" blocks a half-width window on a big monitor
Screen(s): `signed-out/mobile-warning.w1000.png`, `.w390.png` | Kind: UX | Severity: Low
What the user sees: at 1000 px wide a centred 448 px card over a dimmed page: monitor icon, "Best on a larger screen", two
paragraphs, a full-width navy "Continue anyway" (with a heavy black outline). The card itself is the tidiest dialog in the
product. Behind it at 1000 px the hero headline is cut mid-word ("File you / taxes w / confide").
Why it hurts: laptop-only is the owner's rule, but a 1000 px window is half of a 1920 monitor - a normal way to work while
copying numbers from a PDF. A modal stops that user before they have seen anything.
Suggested direction: a thin dismissible strip at 900-1100 px; keep the modal for true phone widths.
How many screens share it: 1.

---

## C. Shell: top bar, person tabs, sidebar, footer

### VS-11 At 1920 the top bar and footer are inset about 100 px from the content they frame
Screen(s): `shell.default-view.w1920.png`, `tax-return.1040-top.w1920.png`, `viewports/identification-taxpayer.default.w1920.png` | Kind: UI | Severity: Medium
What the user sees: the page title starts at x = 444 while the card below starts at x = 344; the Compute / bell / profile
group ends at x = 1,790 while the card ends at x = 1,881. The footer is a 1,400 px strip (x = 420-1,820) in a slightly
different shade, visible as a box floating over the page bottom.
Why it hurts: three left edges (344, 376, 444) in the first 260 px of the page; looks like a layout bug.
Suggested direction: one content width rule shared by top bar, tab row, card and footer.
How many screens share it: every screen at 1920.

### VS-12 The page title names the section, and the screen's own title sits at three different heights
Screen(s): all signed-in | Kind: UI / UX | Severity: Medium
What the user sees: 24px "Get started" / "Personal" / "Incomes" / "Applications" / "Tax Return" at top left. The real
title is the 21.6px heading inside the card, and its top is at y = 174 on Identification, y = 196 on Filing status and all
Applications screens (these add a rule under the title and 21.6 px margins), and y = 256 on the five Get started screens
(below the step pills). Title colour is `#0F172A` on 81 screens and `#111` on the Get started and two Personal screens.
Why it hurts: the biggest text does not say where the user is; the eye has to find the title again on each screen.
Suggested direction: top bar = screen name (section as a small crumb); one title block (size, colour, rule or no rule, gap).
How many screens share it: every screen.

### VS-13 The bell shows "10" and opens ten invented messages
Screen(s): `shell/topbar.png`, `dialog.messages.png`, `dialog.messages.after-compute.png` - `components/app.topbar.ts:116`, `messages/messages-dialog.component.ts:19-40` | Kind: Trust | Severity: High
What the user sees: badge "10" on every screen. The dialog "Messages" lists cards such as "Welcome to TaxBeans", "Filing
deadline reminder" and "W-2 received - We received a W-2 from Acme Corp for the 2026 tax year. Please review it under
Statements -> W-2 to confirm the amounts are correct." Each has a red "Delete". Dates read "09/12/2026, 20:59:41" and in a
capture taken 90 seconds later "09/12/2026, 21:01:08" - the times follow the clock (the file says they are demo data).
Why it hurts: a tax site telling the user it received a W-2 from an employer they never had is alarming. The date is shown
in the browser's regional format with seconds; day-first on this machine, so a US reader takes 09/12 for September 12. Only
2.5 cards fit; the third is cut at the dialog edge with no scroll hint. Dialog height changes with the window (500 px at
768, 566 at 900, 656 at 1080).
Suggested direction: no badge and an empty state until real messages exist; dates as "Dec 9, 2026".
How many screens share it: every screen.

### VS-14 The year box looks like a working control
Screen(s): `topbar.year-select.png` | Kind: UI | Severity: Low
What the user sees: a 74x31 pill with "2026" and a chevron, first item in the action group, a browser-native select (its
arrow and its list look unlike every other drop-down in the app, which are 39 px high with a thin chevron).
Why it hurts: invites a click that offers nothing; the year is also printed in the footer.
Suggested direction: plain text "Tax year 2026" until a second year exists.
How many screens share it: every screen.

### VS-15 After "Compute return" the screen is unchanged; the only plain-words result is on a screen nobody would open
Screen(s): `compute.just-clicked.png`, `compute.finished-no-dialog.png`, `get-started/your-checklist.after-compute.png`, `applications/refund-and-amount-owed-taxpayer.default.png` | Kind: UX | Severity: High
What the user sees: the button turns grey with a spinner and "Computing..." for a few seconds, then goes back to navy. No
message, no number, no time stamp, no change on Form 1040's wrapper or on Your checklist (its after-compute capture differs
from the before one only by the built-in "Messages from your return" note). The sentence the user wants exists exactly once:
Applications > Refund and amount owed, first card, 13.6px regular text: "On the last computed return: you owe $38.00
(line 37), due April 15, 2027."
Why it hurts: the user cannot tell whether the click worked. The answer to "what do I get back / owe" is the ninth item of
a section called "Applications".
Suggested direction: that sentence, large, on a result panel shown after every compute and pinned on the home / checklist
screen, with "last worked out at 9:01 PM".
How many screens share it: whole journey.

### VS-16 While computing, the whole page is blurred under "Saving data..."
Screen(s): `compute.running.png`, `state.loading-overlay.png` | Kind: UX / Language | Severity: Medium
What the user sees: everything, including the sidebar and top bar, goes out of focus behind a grey veil; a white pill
(180x49, radius 999) with a small teal spinner says "Saving data..." (compute) or "Loading data..." (opening a screen).
Why it hurts: wrong words for a calculation; the blur makes each screen change feel heavy and hides what the user was reading.
Suggested direction: progress in the button and a slim bar; no blur; "Working out your return".
How many screens share it: every request over 0.4 s.

### VS-17 Person tabs: the unselected tab does not look like a tab, and the delete button never leaves the row
Screen(s): `person-tabs.family-head.png`, `person-tabs.spouse-added.bar.png`, `person-tabs.dependent.png` | Kind: UI | Severity: Medium
What the user sees: the selected person is a navy chip (53x28, radius 8, 13.6px white). Any other person is bare 13.6px
black text with no border or background ("E2E" next to a navy "Spouse"). On the right, same row: "Add spouse" (122x31),
"Add dependent" (142x31), and a pink "Delete selected" (144x31) that is greyed on the first tab and turns solid red text on
any other. The row is 47 px high; with one person, 580 px of it is empty between the chip and the buttons (1,060 px at 1920).
Screen titles repeat the person: "Employment income (E2E)", "Injured spouse (E2E and spouse)".
Why it hurts: an unselected tab reads as a caption, so the second person is easy to miss; a destructive action is permanently
one finger-slip from "Add dependent".
Suggested direction: all people as outlined chips with the selected one filled, a "+ Add person" chip at the end, removal
inside that person's own screen.
How many screens share it: every screen.

### VS-18 One sidebar link in four is broken across lines with its icon stranded above the text
Screen(s): `sidebar.section-statements.png`, `sidebar.section-incomes.png`, `sidebar.section-deductions.png`, `sidebar.section-applications.png`, `sidebar.all-sections-open.png` | Kind: UI | Severity: High
What the user sees: when a label is too long for one line, the icon stays alone on a first line and the text starts on the
next line at the far left (x = 32) instead of beside the icon (x = 53). Examples: "Business casualties and thefts (Form
4684)", "Low-income housing credit recapture (Form 8611)", "Missing or wrong W-2 or 1099-R (Form 4852)", "Self-employed
health insurance and retirement plans", and 12 of the 33 Deductions links. Statement links also print the name twice:
"Form 1095-B - Health Coverage" and under it "Health Coverage" in 11.5px `#98A2B3` (2.58:1). Measured with every section
open: 188 links are the normal 26 px high; **66 of 254 (26%)** are 46-111 px high - all 51 statement links (two to five
lines each; only 10 are the minimum 46 px) and 15 wrapped links in Incomes / Deductions / Applications.
Why it hurts: the list has no steady rhythm, so it cannot be scanned; the stranded icons look like a rendering fault; the
left text edge jumps between 53 and 32 px.
Suggested direction: icon and text in one row with the text wrapping beside the icon; drop the repeated second line; shorten
labels (the form number can go to a tooltip or a right-aligned grey tag).
How many screens share it: every screen (sidebar).

### VS-19 The sidebar is a 320 px column of small grey text that runs to 13 windows
Screen(s): `sidebar.as-loaded.png`, `sidebar.tax-return-open.viewport.w1366.png`, `sidebar.all-sections-open.png` | Kind: UI / UX | Severity: High
What the user sees: fixed 320 px at all three widths (23% of 1366, 17% of 1920). Links 12.8px `#7B8087` (3.98:1) with
`#98A2B3` icons; section titles 14px bold black with a thin grey icon, a 1 px rule between sections; the section that holds
the open screen is a navy bar - it stays navy when collapsed, so "Get started" is a navy bar with a closed chevron while
another section is open (`sidebar.section-applications.png`). As loaded on this account the sidebar is 8,804 px tall
(9.8 windows at 900; with all open 11,822 px = 13.1 windows). At 1366x768 with Tax Return open, 11 of its 113 links are
visible. The logo and the two bottom buttons scroll away with the list.
Why it hurts: section headers are the only landmarks and they are thousands of pixels apart; nothing is sticky.
Suggested direction: after the list is tailored (SH-13/14): 14px links at 4.5:1 or better, sticky logo, sticky section
header while scrolling inside a section, only one long section open at a time.
How many screens share it: every screen.

### VS-20 Collapsed sidebar shows a red X and a column of unlabeled identical icons
Screen(s): `sidebar.collapsed.png` (+ `.w1366`, `.w1920`) | Kind: UI | Severity: Medium
What the user sees: 72 px rail: red "X", navy flag button, five grey section icons, then the percent icon followed by 14
identical PDF icons running off the bottom (113 in all; rail scroll height 4,394 px). No tooltips were captured.
Why it hurts: a rail of identical icons cannot be used to navigate; the percent sign for "Tax Return" and the squiggle for
"Deductions" are not self-explaining.
Suggested direction: rail shows the section icons only, each opening a fly-out; or remove the collapsed state.
How many screens share it: every screen.

### VS-21 Footer: developer text at 2.3:1
Screen(s): `footer.png` | Kind: Trust / A11y | Severity: Low
What the user sees: a 33 px strip, centred 12px `#94A3B8` on `#F1F5F9` (2.34:1): "Tax Year 2026 | Built Dec 10, 2026 08:59 PM".
The profile menu ends with "Version 1.0.0 - dev". The strip is fixed, so every screen loses 33 px, and each page is always
47 px taller than its window (an 856 px page in an 809 px area), which gives even a one-question screen a scrollbar.
Why it hurts: the only footer in the signed-in app carries a build stamp and no privacy, terms, security or contact link.
Suggested direction: Privacy - Terms - Security - Help - (c) company; build info in an About line; let it scroll with the page.
How many screens share it: every screen.

---

## D. Dialogs, overlays, menus

### VS-22 Five dialog styles
Screen(s): `dialog.*.png`, `menu.profile.png` | Kind: Consistency | Severity: Medium
What the user sees (measured at 1440):

| Family | Used by | Width | Radius | Title | Close | Buttons |
|---|---|---|---|---|---|---|
| A "app dialog" | Messages (576), Profile settings, Payment, Support (512), Before we compute (534) | 512-576 | 16 | 24px/700 | 32 px circle with border | navy 44-45 px, radius 8, 16px/500 |
| B "confirm" | "Clear?", "Remove?", "Delete?" | 512 | 12 | 19.2px/700, one word | bare 40 px "x" | "Cancel" outline + red `#EF4444` 39 px, radius 6, weight 400, different font |
| C "unsaved" | "Leave without saving?" | 512 | 12 | 17.6px/600 | bare 24 px "x" | Stay / Leave (red outline) / Save (navy), 90x40, radius 8, weight 600 |
| D "help" | (i) pop-up | 640 | 12 | 16px/700 on a tinted header strip | green "x" | green text "Close" |
| E "menu" | profile menu | 200 | 6 | - | - | 16px items, larger than any sidebar text |
Button order also differs: A puts the safe choice left and the main right ("Compute anyway" | "Go to Your checklist"); in
Payment the left button "Not now" is a **red** outline (the colour of delete elsewhere); in C "Leave" is the red one.
White on the red confirm button is 3.76:1.
Why it hurts: the same kind of question looks different each time; red means "cancel" in one dialog and "destroy" in the next.
Suggested direction: one dialog shell (width 520, radius 12 or 16, 20px title that is a full question, one close style) and
one button row rule (secondary left, primary right, red only for destruction).
How many screens share it: 11 dialogs captured.

### VS-23 Confirm dialogs: one-word titles and a blue warning sign
Screen(s): `dialog.section-clear-confirm.png`, `dialog.delete-spouse-confirm.png`, `dialog.statement-delete-confirm.png` | Kind: Language / UI | Severity: Medium
What the user sees: title "Clear?" / "Remove?" / "Delete?"; an indigo triangle icon; body "Clear this section? This will
remove any entered data and cannot be undone." / "Remove the spouse? This clears the spouse profile data."
Why it hurts: the title repeats the button and the first sentence repeats the title; the section or person is not named;
"spouse profile data" undersells what is lost (every spouse screen). A warning sign in the link colour does not read as a warning.
Suggested direction: title = the full question with the name ("Remove Maria from this return?"), body = what is lost, button
= the verb + object ("Remove Maria").
How many screens share it: 3 confirm kinds, used on about 100 screens.

### VS-24 Payment dialog (the part that was captured)
Screen(s): `dialog.payment.png` | Kind: Trust | Severity: High
What the user sees: "Payment"; two segment tabs "Enter code" (navy) / "Pay by card"; "Enter the 8-character access code
provided to you."; one box with the sample "ABCD1234"; hint "8 characters, letters or digits."; buttons "Not now" (red
outline) and "Pay now" (greyed navy).
Why it hurts: no price, no statement of what is being bought, no reassurance; the action for typing a code is called "Pay
now"; "provided to you" does not say by whom. The "Pay by card" tab was not captured, so SH-51 stays "from code".
Suggested direction: see SH-50; visually, lead with the price and what it covers, "Apply code" for the code box.
How many screens share it: 1.

### VS-25 "Before we compute" shows an internal screen id
Screen(s): `dialog.compute-scenario-warnings.png` | Kind: Language | Severity: Medium
What the user sees: three amber cards; the first reads "I'm married - Not entered: identification-spouse". The others read
"Not entered: Dependents" and "Not entered: Form 1099-B - Proceeds from Broker Transactions or Capital gain/loss".
Why it hurts: "identification-spouse" is a program name. The cards are not clickable although each names a screen. Behind the
dialog the Compute button is already greyed, so "Compute anyway" looks unavailable.
Suggested direction: plain screen names as links ("Your spouse's details"); one button per card.
How many screens share it: 1.

### VS-26 Profile settings and Support: tall boxes, a button that looks permanently disabled
Screen(s): `dialog.account.png`, `dialog.support.png` | Kind: UI | Severity: Low
What the user sees: four 448x51 boxes (radius 12, 16px text) - taller and rounder than the 41 px, radius-8 boxes on every
input screen. First name and Last name are empty although the top bar says "Ali". "Save changes" / "Submit request" are
full-width 448x45 greyed navy until something changes. Support's message box is 156 px high with "5000 characters remaining".
Profile settings is 610 px high: 79 px clear above and below in a 768 window.
Why it hurts: a second box style inside the signed-in app; the empty name boxes look like lost data.
Suggested direction: the app's standard box; prefill the name; right-aligned normal-width buttons.
How many screens share it: 2 (+ Payment uses the same boxes).

### VS-27 Help pop-up is the widest, plainest dialog and speaks in form lines
Screen(s): `dialog.help-modal.png` | Kind: UI / Language | Severity: Medium
What the user sees: 640x513, title "Wages" at 16px bold on a pale strip, three 16px paragraphs with 1.5 line spacing, the
second starting "**Form 1040 (U.S. Individual Income Tax Return), line 1a** is the total of box 1 of every Form W-2...", the
third "Not on line 1a: a W-2 from a statutory employee (box 13 checked) goes on Schedule C..."; a green "Close" bottom right
and a green "x" top right; 60 px of empty space above "Close".
Why it hurts: the help text is larger (16px) than the question it explains (12.8px) and than the screen's own intro
(14.7px), so the hierarchy is upside down; two close controls in the weakest colour.
Suggested direction: same dialog shell as the others; first paragraph answers "what do I put here" in one sentence; form-line
detail folded under "Where this goes on the return".
How many screens share it: every (i) on about 100 screens.

### VS-28 Save and required-field feedback: three looks in two screenshots
Screen(s): `state.required-missing-filing-status.png`, `state.save-attempt-employment.png` | Kind: Consistency | Severity: Medium
What the user sees: on Filing status a pink banner with dark red bold "Unable to save right now." above the section, plus
red 13.6px "Filing status is required." under the box (the box border stays grey). On Employment the same failure is plain
black text with no background (capture notes item 9). The banner sits 270 px above the Save button on this short screen; on a
long screen it is off-screen.
Why it hurts: the user presses Save at the bottom and the answer appears at the top, in a different style per screen.
Suggested direction: one banner component; show the result beside the button as well; red border on the box that needs fixing.
How many screens share it: about 106 screens with Save.

### VS-29 Drop-down list and date picker
Screen(s): `control.select-open.png`, `control.date-picker-open.png`, `statement.entry-picker-open.w1366.png` | Kind: UI | Severity: Low
What the user sees: the Filing status list opens 941 px wide (1,421 px at 1920) for five short options at 16px, covering the
Prev / Save / Next bar. The date picker is 306x312 with a green selected day and opens at January 1990 for a date of birth;
the box beside it shows dots (hidden value) so the user cannot check what is selected without the eye icon. At 1366 the open
statement Entry list covers the wrapped "Upload statement" button.
Why it hurts: a list far wider than its content makes the options hard to connect to the box; minor polish.
Suggested direction: cap select width at about 360 px for short lists; typed dates with a mask as the main path.
How many screens share it: all selects / dates.

---

## E. Get started (5 screens)

Common frame: tab row (y = 82), step pills (y = 129-167, 37 px high, 13.6px/600, 40 px apart with a short grey dash between), 44 px gap, white
card from y = 211 (radius 12, padding 32), title 21.6px at y = 256, intro 14.4px grey directly under it (4 px), then content.
Section gap inside the card 28 px (Applications use 48). Bottom bar: "Prev" outline left, "Next" navy right, both 110x42.

### VS-30 The step pills wrap at 1366 and take 45 px more
Screen(s): `shell.default-view.w1366.png`, `tiles/.../tax-scenarios-select.with-4-ticked.w1366.t0.png` | Kind: UI | Severity: Medium
What the user sees: at 1366 the fifth pill "Your checklist" drops to a second row at the left, leaving a dash dangling after
"Select statements". The card then starts at y = 256 instead of 211 and the title at y = 301 - 39% of a 768 px window is
used before the screen's title. At 1440 the five pills fit with 58 px to spare; at 1920 they stop at x = 1,343 and 540 px
to their right is empty.
Why it hurts: breaks exactly at the smallest supported width; the pills also repeat the five sidebar links directly to their left.
Suggested direction: shorter labels ("Last year", "Carryovers", "Your year", "Documents", "Checklist") or a compact
"Step 3 of 5" bar; do not show the same five links twice.
How many screens share it: 5.

### VS-31 "Last year's Form 1040": a good first screen whose escape route is the smallest thing on it
Screen(s): `get-started/prior-year-1040.default.png` | Kind: UI / UX | Severity: Medium
What the user sees: a dashed drop zone 993x186 with a round icon, "Drag and drop last year's Form 1040 here" (16px bold) and
"or choose a file - PDF, PNG or JPG up to 10 MB - a clear phone photo works" (13.6px). Under it, on one line: "Don't have
last year's return, or didn't file one?" in grey and the indigo link "Skip and enter my information". Then a rule and a lone
"Next" at the right; no "Prev" (so "Next" is alone and the bar looks unbalanced). 250 px of empty page below the card.
The sidebar label is "Last year 1040", the pill "Last year 1040", the title "Last year's Form 1040".
Why it hurts: "Skip" and "Next" do the same thing in two styles; there is no welcome or outline of the whole job (SH-10); no
word on what happens to the uploaded return or who can see it.
Suggested direction: two equal choices side by side ("Upload last year's return" / "Start without it"), one privacy line.
How many screens share it: 1.

### VS-32 "Prior-year carryovers": 15 rows of tax terms, green links, and a narrower column than the rest of the card
Screen(s): `get-started/prior-year-carryovers.default.png` (tiles t0, t1) | Kind: UI / Language | Severity: Medium
What the user sees: a progress bar "0 of 15 reviewed"; four groups ("Losses carrying forward", "Deductions carrying forward",
"Credits carrying forward", "Alternative Minimum Tax (AMT) carryovers"); each row = empty circle, bold 15.2px name with a (?),
grey 12.8px source line ("From your 2025 Form 8582 (per rental property)"), and a green 16px link at the right ("Suspended
passive losses ->"). Rows are 62 px apart. The list and its progress bar end at x = 1,336 while the rule and "Next" end at
x = 1,369. Page height 1,759 px (2.2 windows).
Why it hurts: the second step of set-up for every user is "Net operating loss (NOL) carryforward", "Suspended at-risk business
loss", "Business interest disallowed under section 163(j)". The empty circles look like radio buttons but are status marks.
The right-hand links are the 2.54:1 green. Two right edges 33 px apart.
Suggested direction: one question first ("Did last year's return leave anything to carry over? Most people: no") that hides
the list; indigo or navy links; align to the card edge.
How many screens share it: 1.

### VS-33 "Select tax scenarios": a strong idea that becomes a 6,100 px page
Screen(s): `get-started/tax-scenarios-select.default.png`, `.with-4-ticked.png`, `.w1366`, `.w1920` | Kind: UI | Severity: Medium
What the user sees: search box (448x38) with "0 selected" beside it; 13 filter chips in three rows ("All 0/106", "Family &
household 0/10"...), each with a count in a grey bubble (11.5px); then 12 headed groups of tick cards in three columns
(left edges 47 / 384 / 720 inside the card). A card = 16 px tick box, 13.6px bold title, 12px grey description of 2-6 lines.
Rows are 92-169 px apart because card height follows the longest description. Ticked cards get a green border and pale blue
fill. With ticks, a "Your scenarios" panel (pale blue, 1 px border) is inserted above the groups listing each choice with
navy pill buttons ("Filing status", "Form 8958", "Schedule D") and white pills for statements.
Numbers: page 6,121 px = 7.6 windows at 1440; 6,600 px at 1366 (9.7 windows of 681 px); 5,293 px at 1920. With 4 ticks the
first tick box is at y = 900 at 1440 and y = 983 at 1366 - **below the first window at both sizes**. The longest description
is 300 characters.
Why it hurts: the page a non-tax person most needs opens, on a return visit, showing chips and a summary but no choices.
Descriptions carry form numbers ("Schedule 8812", "Form 2441", "kiddie tax, Form 8615") the reader does not need to pick a
situation. The navy pills name forms ("Form 8958") and look like buttons of equal weight to real actions.
Suggested direction: one group per view (the chips become tabs), one-line descriptions with "more" on demand, "Your
scenarios" as a collapsed count line; or fold the 106 items into about 12 yes/no questions.
How many screens share it: 1.

### VS-34 "Select statements": clean grid; form numbers lead and the plain name is small
Screen(s): `get-started/statements-select.default.png` | Kind: UI / Language | Severity: Low
What the user sees: five groups ("Employment & compensation", "Investment & capital", "Pass-through, estate & trust",
"Retirement & government benefits", "Other"), three columns, 51 tick cards 60-76 px apart: bold "Form 1099-INT", under it 12px
grey "Interest Income". The ticked "Form W-2" card has a green border. Page 2,026 px (2.5 windows). No search box here
although the scenarios screen has one. Bottom bar Prev / Next, no Save.
Why it hurts: the user knows "interest from my bank", not "1099-INT"; the readable half of each card is the small grey half.
"Other" holds 12 of 51 (mortgage interest, tuition, health coverage - not "other" to their owners).
Suggested direction: plain name first and bold, form number second; add the same search; regroup "Other" (Home, Education, Health).
How many screens share it: 1.

### VS-35 "Your checklist": the best-built screen in the shell, with status marks that disagree
Screen(s): `get-started/your-checklist.default.png`, `.with-4-scenarios.png`, `.after-compute.png` (+ widths) | Kind: UI | Severity: Medium
What the user sees: four groups with a count at the right ("2 of 6 complete", "1 of 1 entered") and a 6 px green progress bar;
rows 55 px apart: status circle, 14px bold name, a pill ("Done" green, "Not started" amber, "Started" green, "1 entered"
green, "Note" grey), and an outline button ("Review" / "Start" / "Enter" / "View"). "Forms to fill in" rows add an
indigo 12.5px "For: I sold stocks, bonds, ETFs or mutual funds". "Messages from your return" shows one four-line note
beginning "Schedule 1 line 1 (taxable state/local refunds) is non-zero. Verify you applied the Publication 525 tax-benefit
rule...".
Problems seen: (a) "Started" is green with a green tick, the same as "Done", so half-finished looks finished; (b) "Not
started" is amber, the warning colour, on a screen that is mostly not started on day one; (c) return forms (Form 8949,
Schedule D) get an eye icon and "View" with no status, mixed into "Forms to fill in"; (d) at 1920 the row is 1,470 px wide
and the name and its button are 1,300 px apart; (e) the page is 1,165 px for a one-W-2 filer but 4,176 px with the full
statement list; (f) after a compute nothing on this screen says so (VS-15); (g) "Next" on this last step leads to
"Address" with no sign that set-up ended.
Why it hurts: this is the natural home screen (SH-17); its status language must be exact.
Suggested direction: grey "Not started", blue "In progress", green "Done", red "Needs fixing"; max row width about 900 px;
a result card on top; plain-words messages.
How many screens share it: 1.

---

## F. Applications (9 screens, default + expanded)

Sidebar: "Child Tax Credit settings, Credits after disallowance, Estimated tax payments, Extension of time, Foreign assets
(Form 8938), Injured spouse (Form 8379), Missing or wrong W-2 or 1099-R (Form 4852), Other payments / credits, Refund and
amount owed". Common frame (9 of 9): card from y = 129; title 21.6px `#0F172A` with "(E2E)" appended, at y = 196; a rule at
y = 244; intro 14.7px grey at y = 271; section boxes (1 px border, radius 16, padding 24) **48 px apart**; section title
15.7px bold; "Clear" pill (radius 999, 12px) top right; label 12.8px/600; box 298x41 grey fill radius 8; rule; "Reset"
(outline, left) and "Save" (110x42, pale blue `#EEF4FF` with indigo text, right).

### VS-36 "Applications" is not a word a filer would look under, and the list mixes four kinds of thing
Screen(s): `sidebar.section-applications.png` | Kind: Language / UX | Severity: High
What the user sees: under one heading, in A-Z order: where the refund goes and bank details ("Refund and amount owed" -
needed by nearly everyone, listed last), payments already made ("Estimated tax payments", "Other payments / credits"),
requests to the IRS ("Extension of time", "Injured spouse"), and three rare technical screens ("Credits after disallowance",
"Child Tax Credit settings", "Foreign assets (Form 8938)"), plus the W-2 substitute ("Missing or wrong W-2 or 1099-R (Form
4852)"), which belongs with documents. The top bar then titles all of them "Applications". The section icon is a pen-on-page.
Why it hurts: the bank-account-for-refund screen, the computed result sentence (VS-15) and the extension are hidden behind a
label that means "apps" or "job applications" to most people.
Suggested direction: "Payments and refund" (refund / bank, estimated payments, other payments, extension) near the end of the
flow; move the rest to where their topic lives (credits, documents, foreign).
How many screens share it: 9.

### VS-37 Four of the nine screens show Reset / Save / Clear with nothing, or almost nothing, to save
Screen(s): `applications/form8862.default.png`, `form-8379.default.png`, `form4852-taxpayer.default.png`, `ctc-actc-screening-taxpayer.default.png`, `31-other-payments.default.png` | Kind: UX / UI | Severity: Medium
What the user sees: "Credits after disallowance" is three bullet lines of status text and still has Reset and Save.
"Injured spouse" is one orange sentence ("Form 8379 ... is only for a joint return. Your filing status is not answered yet on
Filing status ->.") inside a section that has a "Clear" button, then Reset and Save. "Other payments / credits" has six
section boxes of which three are one grey sentence each ("None on the last computed return. It is figured on Fuel tax
credit ->."), 2 boxes to fill in 1,425 px.
Why it hurts: buttons with nothing to act on; whole screens that only say "not for you" still sit in the list and on the
checklist. The "not for you" sentence is orange on Injured spouse, pale grey `#98A2B3` (2.58:1) on Child Tax Credit and
Form 4852, and dark grey on Other payments.
Suggested direction: hide a screen that does not apply (or show one line with a link to the answer that would unlock it);
never show Save without a field; one style for read-only status text, at readable contrast.
How many screens share it: 5 of 9 here; the pattern is likely wider.

### VS-38 Money boxes are a fixed 298 px in a 943 px section, so short forms are tall and half empty
Screen(s): `applications/estimated-tax-payments-taxpayer.*.png`, `refund-and-amount-owed-taxpayer.*.png`, `31-other-payments.*.png` | Kind: UI | Severity: Medium
What the user sees: "Payments for 2026" stacks four 298 px money boxes one under another (75 px per row) with 645 px empty
to their right; three screens further down the same screen puts four "Withheld ..." boxes three-across. Left edges inside a
section: 57 (col 1), 379 (col 2), 702 (col 3), plus 61 and 72 for a tick box and an indented group - 3 to 5 distinct left
edges per screen. Placeholder "0.00" is left-aligned; typed amounts are left-aligned too (as seen with "0.00" in Total tax).
Label-to-box gap is 6 px for text boxes and 11 px for Yes/No groups; question-to-question gaps on one screen: 28, 36, 40, 42,
53, 57, 65 px (Refund and amount owed).
Why it hurts: the same four quarterly amounts are laid out two different ways on one screen; uneven gaps make it hard to see
which label belongs to which box (a select's bottom edge at y = 670 and the next label at y = 679 on Child Tax Credit).
Suggested direction: a 12-column rule - money 3 columns wide and right-aligned, four quarters always in one row, 24 px between
questions, 8 px label-to-control everywhere.
How many screens share it: 5 of 9 here.

### VS-39 Selects and text boxes do not match, and long options are cut
Screen(s): `applications/form-8938.expanded.png` (tile t0), `extension-of-time-taxpayer.expanded.png`, `ctc-actc-screening-taxpayer.expanded.png` | Kind: UI | Severity: Medium
What the user sees: text / money box = 41 px high, radius 8, grey fill, no border, 14.7px text. Select = 39 px high, radius
6, white with a 1 px grey border, 16px text. Side by side ("Type of account" select, "Financial institution" box) they are
two heights, two corner shapes, two text sizes and two fills. "Deposit account (savings, che..." is cut off in its 298 px
select. Date boxes add a bordered white calendar button to a grey box. Multi-line boxes on Form 4852 are a third look (white,
bordered, radius 6, 81 px) and one of them sits beside a grey 41 px TIN box whose label wraps to "(line 6)".
Why it hurts: the owner asked specifically about "shapes and sizes of the boxes"; here one row can hold three box styles.
Suggested direction: one field skin (height 40, radius 8, 1 px border, white) for text, money, select, date and text area;
selects as wide as their longest option.
How many screens share it: all 9 (wherever a select or date appears).

### VS-40 Section boxes inside the card inside the page: three nested frames and 48 px gaps
Screen(s): all 9 | Kind: UI | Severity: Low
What the user sees: grey page > white card (padding 32) > bordered section (padding 24) - content starts 57 px inside the
card. Sections are 48 px apart and each ends with 24-40 px of empty space, so on "Refund and amount owed" (7 sections, 2,249 px)
about 290 px is gap between boxes and the first window shows 3.5 sections holding 3 questions. Section titles carry form
references: "Refunded credits (Schedule 3-A)", "Underpayment penalty (line 38)", "Penalty waiver and annualized income
(Form 2210 Part II)", "Net 965 tax paid in installments (line 13d)".
Why it hurts: low density without clearer grouping; the titles are addresses on a tax form, not topics.
Suggested direction: drop one frame (sections as headed groups with a rule, 32 px apart); plain titles with the form line in help.
How many screens share it: 9 here; same frame on 79 of 85 personal screens per `data/consistency_outliers.md`.

### VS-41 "Save" is the palest button on the screen
Screen(s): all 9 (and `state.required-missing-filing-status.png`) | Kind: UI | Severity: Medium
What the user sees: "Save" 110x42, fill `#EEF4FF`, indigo text - it looks disabled. "Reset" beside the left edge has a border
and an icon and looks stronger. On the six Personal screens "Next" (solid navy) sits beside the pale "Save". Applications
screens have no Prev / Next at all, so each one is a dead end.
Why it hurts: the action that keeps the user's work is the least visible control, and it is 900 px away from "Reset".
Suggested direction: solid primary "Save and continue" at the right, quiet text "Reset" (with confirmation) well away from it.
How many screens share it: about 79 screens with Reset / Save.

---

## G. The three window sizes

| | 1366x768 | 1440x900 | 1920x1080 |
|---|---|---|---|
| Sidebar | 320 px = 23% | 22% | 17% |
| Content column | 983 px | 1,057 px | 1,537 px |
| First window used by chrome before the card (normal screen) | 129 + 33 px footer = 21% | 18% | 15% |
| Same on Get started (pills) | 256 + 33 = **38%** (pills wrap) | 211 + 33 = 27% | 23% |
| Sign-up | scrolls (1,031 px) | scrolls | fits |
| Tax Return links visible of 113 (other sections closed) | 11 | about 15 | about 20 |

Cramped or scrolling at 1366: sign-up (VS-6); step pills wrap (VS-30); the statement toolbar wraps - "Upload statement"
falls to a second row at the far left and the bar doubles from 39 to 94 px (`statement.toolbar.w1366.png`); Form 1040 preview
starts at y = 417 because the "Compare filing options" panel (178 px) and the Save as PDF row sit above it, so the first
window shows the form only down to "Filing Status" (`tax-return.1040-top.w1366.png`); scenarios page 9.7 windows. No sideways
page scroll at 1366 on any of my screens; one cut-off select (VS-39).

Wasted at 1920: nothing has a maximum width. Identification's "Occupation" box is 1,473 px wide and "Middle initial" 287 px
(`viewports/identification-taxpayer.default.w1920.png`); intro lines run to about 1,500 px (over 200 characters a line);
checklist rows put the name 1,300 px from its button; the Form 1040 page stays 816 px wide centred with 330 px of white each
side inside the card; the tab row is 1,060 px empty; the top bar and footer are inset (VS-11). Dialogs stay 512-576 px and
look right.

---

## Missing (noticed in this area)

- A landing page and any public pages (pricing, security, about, contact, privacy, terms).
- A welcome / "how this works" screen after first sign-in, and an end-of-set-up moment after step 5.
- A result surface after Compute (VS-15) and a "last computed / out of date" mark near the button.
- An empty state for Messages; real unread count.
- A way to see the hidden value of a field at the moment of entry in pickers (date of birth shows dots behind the calendar).
- Sticky section header or search in the sidebar; "where am I" mark that survives collapsing a section.
- A session-timeout warning, an offline banner and the update banner were not captured, so their look is unknown.
- Company identity in the app: no name, no (c) owner, no contact anywhere in the signed-in shell.

---

## The dominant pattern in this area (candidate standard, with its measured values)

- **Frame**: sidebar 320 px white with 1 px right border; top bar 58 px white; page background `#F1F5F9`; content padding 24 px;
  one white card, radius 12, padding 32, no visible border.
- **Title block** (most common, Applications and 81 input screens): h3 21.6px/700 Sora `#0F172A`, margins 21.6 px, a 1 px rule,
  then intro 14.7px grey. (Get started uses the tighter variant: title, 4 px, intro, no rule - this reads better.)
- **Section**: 1 px `#E4E7EC` border, radius 16, padding 24, title 15.7px/700, "Clear" pill top right; 48 px between sections.
- **Question**: label 12.8px/600 above the control, 6 px gap; (i) icon at the right end of the label row; box 298x41, radius 8,
  grey fill, no border; three columns at x = 57 / 379 / 702 inside the card; Yes/No as 20 px circles with 13.6px labels.
- **Actions**: rule, then buttons 110x42 radius 8 - left outline ("Prev" or "Reset"), right primary ("Next" navy) or pale "Save".
- **Dialog**: 512 px, radius 16, title 24px/700, round bordered close button, navy 44 px buttons.
- **Status pill**: radius 999, 12.5px/600, tinted background (green / amber / grey).
What should change before this becomes the standard: bring label text to 14 px, give boxes a border, unify select and box,
cut section spacing to 32 px, make Save a solid primary, set a maximum content width (about 960 px), and replace emerald with
the brand action colour.

## The 10 worst screens / states in this area

1. Sidebar with a long section open - `sidebar.section-statements.png`, `sidebar.section-deductions.png` (VS-18, VS-19).
2. Screen after Compute return - `compute.finished-no-dialog.png` (VS-15).
3. Messages dialog with the "10" badge - `dialog.messages.png` (VS-13).
4. Sign-up at 1366x768 - `signed-out/sign-up.invalid-values.w1366.png` (VS-6, VS-7, VS-9).
5. Select tax scenarios with ticks at 1366 - `tax-scenarios-select.with-4-ticked.w1366.png` (VS-33, VS-30).
6. Sign-in / landing - `signed-out/sign-in.png` (VS-3, VS-5, VS-9).
7. Other payments / credits - `applications/31-other-payments.default.png` (VS-37, VS-40).
8. Prior-year carryovers - `get-started/prior-year-carryovers.default.png` (VS-32).
9. Collapsed sidebar - `sidebar.collapsed.png` (VS-20).
10. Payment dialog - `dialog.payment.png` (VS-24).

## Top 10 issues

1. **VS-15** Nothing changes after Compute return; the one plain result sentence is buried in Applications > Refund and amount owed.
2. **VS-18** 26% of sidebar links wrap with the icon stranded on its own line and the text out-dented; statement names printed twice.
3. **VS-13** Bell badge "10" opening ten invented messages, one claiming a W-2 was received from "Acme Corp", with day-first dates.
4. **VS-2** Navy, emerald and indigo all act as "the" accent; emerald text and buttons are 2.54:1.
5. **VS-3 / VS-9** No landing page, no trust cues, dead legal links that look live, a required agreement that cannot be read.
6. **VS-19** Sidebar: 320 px of 12.8px grey text, 9.8 windows tall as loaded, nothing sticky.
7. **VS-36** "Applications" hides the refund / bank screen, the extension and the payments under a word nobody would look for.
8. **VS-22** Five dialog styles; red means "not now" in one and "delete" in another.
9. **VS-6 / VS-30 / G** At 1366x768: sign-up button below the fold, step pills wrap, statement toolbar wraps, 38% of the Get started window is chrome.
10. **VS-39 / VS-38 / VS-41** Boxes: select and text box differ in height, corner, fill and text size; fixed 298 px money boxes; the palest button is Save.

## What I did not look at

- The real verify-code step, sign-in error messages, the submitted sign-up page, "Forgot password" - not captured.
- The "Pay by card" tab, payment success state, the blocking "Fix these items first" / "Items to review" dialogs, the update
  banner, the inactivity sign-out, upload progress / extraction results, Save-as-PDF output - not captured.
- "Family Head" as a visible label - not in any capture (console evidence only).
- Hover, pressed and keyboard-focus states of shell controls (only one text-box focus and one sign-in focus were captured);
  tooltips; animation.
- Spouse and dependent variants of the Applications screens; only the family-head tab was viewed, plus one dependent and one
  spouse shell capture.
- Tiles of the middle of the 6,000 px scenarios page and of the 4,000 px checklist were sampled (top and bottom), not read
  row by row; Form 8938 expanded was read in 2 of 4 tiles.
- The inside of Form 1040 and Form W-2 (frozen layouts) - only their wrappers.
- Contrast figures for disabled buttons are estimates from the picture; all others are computed from the measured colours.
- Colours and fonts are as rendered in headless Chromium at 100% zoom; no check on Windows scaling (125% / 150%), which on a
  1366 or 1920 laptop is common and would make every "1366" problem here apply to larger screens too.
