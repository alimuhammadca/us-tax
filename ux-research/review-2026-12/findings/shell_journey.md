# Shell and end-to-end journey - findings (SH)

Reviewer scope: outer shell and the journey from sign-up to "I have my return", read from source under
`C:/us-tax/us-tax-ui/src` on 2026-12-10. **Everything here is from code, not seen live** - no browser, no build. Where a
finding depends on how the browser resolves something (pixel heights, which CSS rule wins), it says "estimate".

File references are `path:line` relative to `us-tax-ui/src/app/` unless they start with `styles.scss` or `index.html`.

Counts by severity: **High 15, Medium 26, Low 13** (54 findings).

---

## The journey in numbers (reference for the findings)

**New user, from the first page to the first useful screen**

| # | Screen | What the user does | Inputs |
|---|---|---|---|
| 1 | `/auth/sign-in` (the app has no landing page; `/` redirects here, `app.routes.ts:12,26`) | Clicks "Create account" | 0 |
| 2 | `/auth/sign-up` | First name, Last name, Email, Password, Confirm password, Phone, tick Terms, "Create account" | 6 boxes + 1 tick |
| 3 | Green note "Account created - please verify your email." | Leaves the app, opens the email, clicks the link | 0 |
| 4 | Back on sign-up, clicks "Sign in"; types Email and Password **again** | "Sign in" | 2 boxes |
| 5 | `/auth/verify-code` "Confirm your phone" (or "Verify your email first" if step 3 was skipped) | Types the texted code, "Verify" | 6 digits |
| 6 | `/app` opens on "Last year's Form 1040" (Get started step 1 of 5) | - | - |

Total: 4 screens, 1 email round trip, 1 text message, **8 typed boxes + 6 digits + 1 tick, 5 button clicks**, and the
password is typed three times (twice on sign-up, once on sign-in). A returning user types 2 boxes + 6 digits on every
sign-in, and is signed out after 1 hour idle.

**Sidebar items on the Family Head tab, no spouse, one W-2 (counted from the arrays in `shell/shell.component.ts`)**

| Section | Items shown | Open at start? | A one-W-2 filer needs |
|---|---|---|---|
| Get started (`:1537`) | 5 | open | 3-5 |
| Personal (`:958-965`) | 6 | open | 3-4 (Identification, Address, Filing status, Digital assets) |
| Statements (`:1424-1435`) | 1 (Form W-2, chosen by default) | closed | 1 |
| Incomes (`:976-1054`, 71 entries, 37 not `-spouse`) | 37 | closed | 0-1 (Employment) |
| Deductions (`:1056-1131`, 67 entries, 34 not `-spouse`, Form 5405 hidden after 2024) | 33 | closed | 0-1 (Standard or itemized) |
| Applications (`:1133-1167`) | 9 | closed | 1 (Refund and amount owed) |
| Tax Return (`:1192-1199` + `:1790-2251`: 4 fixed + 116 add sites, all behind `if (true /* ... */)`) | about 115-120 | **open** | 1 (Form 1040) |
| **Total** | **about 205-210** | about 130 visible at once | **about 10-14 (roughly 6%)** |

The Spouse tab repeats Get started 5, Personal 6, Incomes 34, Deductions 33, Applications 7. A dependent tab has
Personal 2, Statements picker, Incomes 8, Deductions 1, Applications 1.

---

## A. First impression and entry

### SH-1 The promise on the sign-in page does not match the product
Screen(s): all three auth screens - `auth/auth-shell.component.ts:15-19` | Kind: Language / Trust | Severity: Medium
What the user sees: headline "File your taxes with confidence" and "Create your account to manage tax returns, upload
documents, track filing progress, and stay updated all in one secure dashboard."
Why it hurts: there is no filing step, no filing-progress tracking and no dashboard in the app (see SH-25, SH-26). The
first sentence a new user reads sets an expectation the product does not meet. It also says nothing an ordinary filer
wants to know: what it costs, how long it takes, what they need to have ready.
Suggested direction: three plain facts instead (what you get, what you need, what it costs) and wording that matches what is built.
How many screens share it: 3 (sign-in, sign-up, code).

### SH-2 "Privacy policy" and "Terms & conditions" links do nothing, yet sign-up requires agreeing to the terms
Screen(s): auth footer `auth/auth-shell.component.ts:38-39`; sign-up tick `auth/auth-sign-up.component.ts:65-68,71` | Kind: Trust | Severity: High
What the user sees: footer links "Privacy policy" and "Terms & conditions" (`href="#"` with the click cancelled), and a
required tick "I agree to the Terms and Conditions" whose label is plain text, not a link. "Create account" stays
disabled until it is ticked.
Why it hurts: a person is asked for their Social Security number a few screens later. They cannot read what they agreed
to or how their data is used. This is the single weakest trust moment in the journey.
Suggested direction: real pages, linked from the tick label and from inside the signed-in app as well (SH-52).
How many screens share it: 3 auth screens; the signed-in app has no legal links at all.

### SH-3 Sign-up ends in a dead end: the user is signed out and must come back and type everything again
Screen(s): `auth/auth-sign-up.component.ts:22-29` (note), `:177-183` (sign-out after sign-up) | Kind: UX | Severity: High
What the user sees: after "Create account" the form is replaced by "Account created - please verify your email. We sent
a verification link to x@y. Open it, then sign in - you'll then add your phone as a second factor to finish securing your
account." The only action is the small text link "Sign in" under it.
Why it hurts: the page gives no button to continue, no "Resend email" (that exists only later, on the code screen,
`auth/auth-verify-code.component.ts:52`), and no "I've verified" check. The user re-types email and password on the
sign-in page seconds after typing them twice. If the email is slow they are stuck on a page with nothing to press.
Suggested direction: keep the user on one "Check your email" step with Resend and "I've verified - continue", then go
straight to the phone code without a second password entry.
How many screens share it: 1.

### SH-4 Security wording is technical: "second factor", "phone factor", "enrollment", "reCAPTCHA"
Screen(s): sign-up `auth/auth-sign-up.component.ts:19,27-28,60`; code screen `auth/auth-verify-code.component.ts:38,356,358,363` | Kind: Language | Severity: Medium
What the user sees: label "Phone number (second factor)"; "you'll add your phone as a second layer of security"; "add
your phone as a second factor to finish securing your account"; errors "Please verify your email address (check your
inbox) before adding a phone factor.", "Your session expired. Please sign in again to finish enrollment.", "reCAPTCHA
verification failed. Please reload and try again."
Why it hurts: the brief's reader does not know these words. The good plain version already exists elsewhere: "so we can
text you a sign-in code each time you sign in" (`service/account-check.interceptor.ts:21`).
Suggested direction: one phrase everywhere - "the code we text to your phone" - and "Mobile phone number".
How many screens share it: 2 screens, 7 strings.

### SH-5 Password rule says 10 characters in the hint and 8 in the error; raw error codes can reach the user
Screen(s): `auth/auth-sign-up.component.ts:51` vs `:204`; `:210`; `auth/auth-verify-code.component.ts:368-369` | Kind: Language / Consistency | Severity: Medium
What the user sees: hint "At least 10 characters, with a mix of upper and lower case letters, numbers, and symbols."; on
a rejected password "Password is too weak. Use at least 8 characters with letters, numbers, and symbols."; on an unknown
failure "Unable to create account (auth/xyz). Please try again." / "Verification failed (auth/xyz). Please try again."
Why it hurts: two different rules for one box; the mix rule is only checked by the server after submit (the form checks
length only, `:50`); a code like `auth/operation-not-allowed` means nothing to the user.
Suggested direction: one rule, checked as the user types with a tick list; never print the code.
How many screens share it: 2.

### SH-6 The three auth screens are styled three different ways
Screen(s): `auth/auth-sign-in.component.ts:58-67`, `auth/auth-sign-up.component.ts:88-108`, `auth/auth-verify-code.component.ts:98-110` | Kind: Consistency / UI | Severity: Medium
What the user sees (from the CSS):
- Heading: sign-in "Sign in" 1.4rem `#0f172a`; sign-up "Simple tax filing starts here" 1.875rem bold `#111111`; code screen 1.4rem.
- Intro text: grey `#64748b` 0.95rem on sign-in and code; black `#111111` 1rem on sign-up.
- Boxes: sign-up has its own boxes (12px corners, 1px border, 0.875rem padding, `:94`); sign-in uses the global box (0.5rem corners, no border, `styles.scss:1142-1151`).
- Main button: sign-up is a custom navy `#23305a` full-width button (`:103`); sign-in and Verify are PrimeNG `pButton`
  with no colour set, so they take the theme primary, which is teal `#0ea5a4` (`styles.scss:15`) or the Aura default
  green - not navy (estimate; see SH-40, SH-43).
- Text links: navy, no underline on sign-in (`:64`); indigo `#3538cd`, underlined on the code screen (`:105-106`).
- Labels: weight 600 grey `#475569` on sign-in; weight 500 black on sign-up.
Why it hurts: three consecutive screens look like three products at the moment the user decides whether to trust the site.
Suggested direction: one auth form style shared by all three.
How many screens share it: 3.

### SH-7 The brand mark is drawn twice with two different reds, and the name is written three ways
Screen(s): `auth/auth-shell.component.ts:25-28,124,135`; `shell/shell.component.ts:312-315`, `shell/shell.component.scss:165,176`; `index.html:5` | Kind: Consistency | Severity: Low
What the user sees: wordmark "TAX" over a small "BEANS"; the red X is `#c70026` on the auth pages and `#D92D20` in the
sidebar. The browser tab says "TaxBeans - Every bean counts"; the mark's screen-reader name is "TAX BEANS"; the update
banner says "TaxBeans". `public/logo.jpeg` exists but is commented out (`shell.component.ts:316-320`).
Why it hurts: the name stays (owner), so it should look one way. In the mark, "BEANS" is 0.7rem grey - the product reads as "TAX".
Suggested direction: one wordmark component, one red, "TaxBeans" as one word for screen readers.
How many screens share it: every screen.

### SH-8 Sign-in errors are not announced and the page has no "show password"
Screen(s): `auth/auth-sign-in.component.ts:51-52`; `auth/auth-sign-up.component.ts:57,81-82` | Kind: A11y / UX | Severity: Low
What the user sees: "Incorrect email or password." appears as red text at the very bottom of the panel, below the links;
it has no `role="alert"` (the reset note at `:47` does have `role="status"`). Password boxes have no show/hide.
Why it hurts: a screen-reader user hears nothing after a failed sign-in; red-only text far from the box that caused it.
Suggested direction: error next to the button, announced; show/hide on password boxes.
How many screens share it: 3.

### SH-9 Refreshing the code screen throws the user back to sign-in
Screen(s): `auth/auth-verify-code.component.ts:158-161` | Kind: UX | Severity: Low
What the user sees: after F5 on "Verify it's you", the sign-in page with empty boxes and no explanation.
Why it hurts: the code flow lives only in memory. A user who reloads while waiting for the text starts over silently.
Suggested direction: say why ("Please sign in again to get a new code").
How many screens share it: 1.

### SH-10 The first screen after sign-in is an upload request, with no welcome and no picture of the whole job
Screen(s): `shell/shell.component.ts:2377-2388` (first session opens `prior-year-1040`); `forms/form-prior-year-1040.component.ts:34,58-61`; steps bar `components/get-started-steps.component.ts:21-32` | Kind: UX | Severity: High
What the user sees: sidebar with about 130 visible links, a row of five pills "1 Last year 1040 - 2 Prior-year carryovers -
3 Select tax scenarios - 4 Select statements - 5 Your checklist", and a card "Last year's Form 1040 - Upload the 2025 tax
return you filed and we'll fill in your Personal information".
Why it hurts: nothing says what the product will do, how many stages there are, or that the upload is optional and
skippable up front. The five steps are set-up only; what comes after step 5 (the actual return, computing, getting the
forms) is not shown anywhere. Step 2 "Prior-year carryovers" is a term most filers do not know and for most is empty.
Suggested direction: a short start screen: "Here is how this works" in 4 stages (About you - Your documents - Review -
Get your return), then the first question.
How many screens share it: 1 (entry), but it frames the whole journey.

### SH-11 Step 2 of Get started can never show a tick
Screen(s): `components/get-started-steps.component.ts:87-95` | Kind: UX | Severity: Low
What the user sees: steps 1, 3, 4 and 5 turn green with a tick when done; "Prior-year carryovers" stays a grey "2" forever
(`isDone` has no case for `prior-year-carryovers`, so it returns false).
Why it hurts: a progress row with one step that never completes reads as "you missed something".
Suggested direction: mark it done once visited/saved or answered "none", or fold it into step 1.
How many screens share it: 5 Get started screens show the bar.

### SH-12 Empty state says "Select a form from the explorer"
Screen(s): `shell/shell.component.ts:424` | Kind: Language | Severity: Low
What the user sees: "Select a form from the explorer" when no screen is selected.
Why it hurts: "explorer" is a developer word for the sidebar; nothing else in the app uses it.
Suggested direction: never show an empty main area; fall back to the home/checklist screen.
How many screens share it: 1.

---

## B. Navigation model as built

### SH-13 The sidebar lists about 205-210 items; a one-W-2 filer needs about 12
Screen(s): `shell/shell.component.ts:1420-1454` (sections), item arrays `:958-1199`, filters `:1592-1636` | Kind: UX | Severity: High
What the user sees: under Incomes 37 links such as "Archer MSA / LTC (Form 8853)", "Business casualties and thefts (Form
4684)", "Farm income averaging (Schedule J)", "Like-kind exchanges (Form 8824)", "Tax treaty positions (Form 8833)"; under
Deductions 33 links such as "Carbon oxide sequestration credit (Form 8933)", "Advanced manufacturing production credit
(Form 7207)", "Clean hydrogen production credit (Form 7210)".
Why it hurts: the only filters are person tab and tax year (`:1594-1601`, `:1611-1614`). The user's own answers on
"Select tax scenarios" - which already map each of more than 100 situations to forms (`data/tax-scenarios.ts:22-32`) - do **not**
shorten the list. The owner's goal is "never confuse"; an oil-and-gas-grade credit list shown to a wage earner is the
opposite. Statements is the one section that is already tailored (`:1427-1428`).
Suggested direction: show only what the user's year needs, with a clear "Show all topics" escape (see section H).
How many screens share it: every screen (the sidebar is always there).

### SH-14 The Tax Return section is open by default and lists about 115-120 forms, sorted so Form 1040 is not first
Screen(s): `shell/shell.component.ts:904-914` (not in the closed set), `:1792-1805` (the TEMP gates), `:1452` + `:1462-1468` (alphabetical sort) | Kind: UX | Severity: High
What the user sees: on first load, below Get started and Personal, a list like "Form 172, Form 461, Form 982, Form
1040, Form 1040-NR, Form 1040-SR, Form 1040-SS, Form 1062 ... Schedule 1, Schedule 1-A, Schedule 2 ...", every
entry with a PDF icon, most of them blank previews.
Why it hurts: the owner's rule is "only the forms relevant to this return, Form 1040 first, then schedules, then other
forms". The numeric-aware alphabetical sort puts Form 172, Form 461 and Form 982 above Form 1040 and all schedules after every
"Form". And the section the user needs last is the one open first.
Suggested direction: restore the gates (each original condition is still in the code as a comment beside `if (true`),
order 1040 - schedules - other forms, keep the section closed until a return has been computed.
How many screens share it: every screen.

### SH-15 Every section is sorted A-Z, so the order is not the order a person works in
Screen(s): `shell/shell.component.ts:1439,1448-1452,1456-1468` | Kind: UX | Severity: High
What the user sees: Personal reads "Address, Digital assets, Filing status, Identification, Presidential election
campaign, Third party designee". Incomes starts "Adoption expenses, Archer MSA / LTC (Form 8853), Business casualties and
thefts (Form 4684), Business income (Schedule C), Business property sales (Form 4797), Capital gain/loss, Child and
dependent care, Combat pay, Depreciable assets (Form 4562), Dividend income, Employment ...".
Why it hurts: who you are (Identification) comes fourth, after crypto. Employment - the commonest income - is eleventh,
behind casualties and depreciation. A-Z helps someone who knows the name of what they are looking for; this user does not.
"Child and dependent care" and "Adoption expenses" sit under Incomes, and "Earned income credit", "Education credits" sit
under Deductions - the section names do not match what is in them.
Suggested direction: a hand-set order by how common and how early each topic is; group by plain themes (Work, Savings and
investments, Home, Family, Health, Business) rather than Incomes / Deductions / Applications.
How many screens share it: every screen.

### SH-16 Prev / Next covers 11 screens and then stops; all other screens have no Next
Screen(s): `shell/shell.component.ts:2751-2765` (order = Get started + Personal only); `service/form-navigation.service.ts:26-36`; `components/form-actions.component.ts:31-56` (used in 106 form files) | Kind: UX | Severity: High
What the user sees: Next walks Last year 1040 - Prior-year carryovers - Select tax scenarios - Select statements - Your
checklist - Address - Digital assets - Filing status - Identification - Presidential election campaign - Third party
designee. On "Third party designee" there is no Next. On every Incomes, Deductions and Applications screen the bar shows
only "Save" (plus "Reset" on some). On a dependent tab the order is the single screen "dependent" (`:2758`).
Why it hurts: the user is led by the hand through 11 screens, in A-Z order (Address before Identification), and is then
left at "Third party designee" - a rarely-needed screen - with no pointer to their W-2, to Compute return, or to
anything. The guided part ends exactly where the real work starts.
Suggested direction: one continuous path that covers the user's own list (personal - documents - topics - review -
result), with a last step that is "See your result".
How many screens share it: 11 screens have Prev/Next; about 95 input screens have Save only.

### SH-17 "Your checklist" is the only place that shows progress, and it sits at step 5 of the set-up
Screen(s): `forms/form-your-checklist.component.ts:69-198`; `service/checklist-status.service.ts:4-8` | Kind: UX | Severity: High
What the user sees: a good screen - "Your information: 3 of 6 complete" with a bar, "Statements to enter: 0 of 1
entered", "Forms to fill in: 1 of 4 started", "Messages from your return" with "Must fix / Note" and "Fix" buttons, and
"Everything on your checklist is done. You can compute your return."
Why it hurts: it is the fifth pill of "Get started", before the user has entered anything, so on first visit it reads as
a list of failures. Nothing in the sidebar, the topbar or the person tabs shows done / not done; the sidebar item model
has no status field at all (`shell.component.ts:2811-2822`). The completion flag is not kept between sessions
(`checklist-status.service.ts:6-7`). After computing, the user is not brought back to it.
Suggested direction: make this screen the home of the signed-in app and carry its ticks into the sidebar (section H, model C + A).
How many screens share it: 1 screen holds all progress for about 100.

### SH-18 The big title in the top bar is the section name, not the screen name
Screen(s): `components/app.topbar.ts:30`; `shell/shell.component.ts:1321-1325`; `styles.scss:835-841` | Kind: UX | Severity: Medium
What the user sees: 1.5rem bold "Personal", "Incomes", "Deductions", "Applications" or "Tax Return" at the top left; the
screen's own name appears only as an `h3` inside the card. If the open screen is not in any section the title falls
back to "Tax Return".
Why it hurts: the largest text on the page does not say where the user is. "Applications" as a page title for "Refund and
amount owed" or "Child Tax Credit settings" is misleading. The browser tab title never changes (`index.html:5`), so
history and bookmarks all read the same.
Suggested direction: title = person + screen ("Maria - Employment"); section as a small crumb; set the tab title too.
How many screens share it: every screen.

### SH-19 Current location is shown by colour only, and collapsing hides it
Screen(s): `shell/shell.component.ts:322,866`; `shell/shell.component.scss:277-290,361-368` | Kind: UX / A11y | Severity: Medium
What the user sees: the open screen's link gets a pale blue background `#EEF4FF` with navy text; its section header turns
solid navy. If the user collapses that section the link is hidden and only the navy header remains.
Why it hurts: no `aria-current` on the link, no `aria-expanded` on the section buttons. Sidebar links are 0.8rem
(12.8px) grey `#7B8087` on white, contrast 3.98:1 - under the 4.5:1 minimum - and their icons `#98A2B3` are 2.58:1.
Suggested direction: `aria-current="page"`, `aria-expanded`, darker 14px link text, a left bar as a second cue.
How many screens share it: every screen.

### SH-20 "Family Head" as a tab name; clicking a person tab always jumps to Identification
Screen(s): `shell/shell.component.ts:2518-2524` (labels), `:2286-2297` (jump), `:351-405` (tabs) | Kind: Language / UX | Severity: Medium
What the user sees: until a first name is saved, tabs read "Family Head", "Spouse", "Dependent 1". Clicking any person
tab opens that person's "Identification" (or "Dependent") screen, whatever was open before.
Why it hurts: "Family Head" is not a term from the tax forms or from everyday speech (the forms say "you"; "head of
household" is a filing status and will be confused with it). Comparing the same topic for two people (my Employment, my
spouse's Employment) costs a tab click plus finding the screen again each time. The tabs are plain buttons with no
`role="tab"` / `aria-selected`, and their icons are hidden (`shell.component.scss:78-80`).
Suggested direction: "You" until a name exists; keep the same topic when switching person where one exists.
How many screens share it: every screen.

### SH-21 "Delete selected" sits beside "Add spouse" / "Add dependent" and does not say what it deletes
Screen(s): `shell/shell.component.ts:395-403,2461-2501`; `shell/shell.component.scss:121-137` | Kind: UX / Language | Severity: Medium
What the user sees: three buttons at the right of the person tabs: "Add spouse", "Add dependent", and a red "Delete
selected" (greyed on the Family Head tab). Confirm texts: "Remove the spouse? This clears the spouse profile data." /
"Remove this dependent? This deletes the saved data."
Why it hurts: "selected" refers to the active tab, which the user may not connect. A destructive button lives at the
same level and size as the add buttons on every screen. If deleting a dependent fails, the error only goes to the
console (`:2496-2498`) - the user sees nothing. The spouse text says "profile data" although the spouse tab holds up to
about 85 screens of answers; it does not say what happens to those.
Suggested direction: move removal into the person's own screen ("Remove Maria from this return"), name the person, say what is lost, report failure.
How many screens share it: every screen.

### SH-22 No web addresses for screens: Back, bookmarks and "open in new tab" do not work inside the app
Screen(s): `app.routes.ts:24` (one route, `/app`); `service/form-navigation.service.ts:23,38-42` (a signal holds the open screen) | Kind: UX | Severity: Medium
What the user sees: the address bar always says `/app`. The browser Back button leaves the app (to the sign-in redirect)
instead of going to the previous screen. A support agent cannot send a link to a screen.
Why it hurts: Back is the commonest navigation habit on the web. Mitigations that do exist: the last screen and person
are remembered on the server and restored at next sign-in (`service/last-page.service.ts:15-19`,
`shell.component.ts:2363-2393`), and screens opened from a link show "Back to <screen>" (`shell.component.ts:407-412`).
Suggested direction: put person + screen in the address (`/app/you/employment`); keep last-page restore.
How many screens share it: every screen.

### SH-23 Two dead buttons at the bottom of the sidebar
Screen(s): `shell/shell.component.ts:331-340` | Kind: UX / Trust | Severity: Medium
What the user sees: "Profile & preferences" and "System setup" at the foot of the sidebar. Neither has a click handler.
Why it hurts: buttons that do nothing look broken. "System setup" is an admin phrase. The real profile screen is under the
person icon in the top bar, where the menu item is called "Account" and the dialog it opens is titled "Profile settings"
(`components/app.topbar.ts:139`, `account/account-dialog.component.ts:75`) - three names for one thing.
Suggested direction: remove both; one name ("Your account").
How many screens share it: every screen.

### SH-24 Sidebar layout state is not remembered, and the default eats 23% of a 1366 screen
Screen(s): `shell/shell.component.ts:909-954`; `shell/shell.component.scss:25-31,186-191` | Kind: UI | Severity: Low
What the user sees: sidebar 320px wide (drag range 260-480, mouse only), which leaves 1046px at 1366 wide and 998px
inside the 1.5rem padding. Width, collapsed state and which sections are open all reset on reload. Collapsed, the bar is
72px and shows the brand only - no icons to navigate with.
Why it hurts: the long item labels ("Alternative fuel vehicle refueling credit (Form 8911)") are why 320px is needed; a
shorter, plainer list would allow about 260px. The resize handle has `role="separator"` but no keyboard support.
Suggested direction: 260-280px with short labels; remember the state; collapsed bar shows section icons.
How many screens share it: every screen.

---

## C. Compute and results

### SH-25 After "Compute return" succeeds, nothing happens: no message, no refund figure, no next step
Screen(s): `components/app.topbar.ts:228-308` (success path ends at `:291-304`); `forms/form-tax-return-1040.component.html:1-25` | Kind: UX | Severity: High
What the user sees: the button reads "Computing..." with a full-screen wait, then returns to "Compute return". The screen
they were on is unchanged. By design the app does not open Form 1040 (`:298-304`).
Why it hurts: the one number the user came for - refund or amount owed - is shown **only** as line 35a / line 37 on the
Form 1040 picture (`forms/form-tax-return-1040.component.ts:1138`). No other place in the shell, top bar, checklist or
any summary shows it (searched all of `shell/`, `components/`, `forms/` for refund / amount owed text). The user must
know to open Tax Return - "Form 1040" (fourth in an A-Z list of about 118) and read a tax form.
Suggested direction: a result screen after every compute: "Your refund: $X" or "You owe: $X", how it was worked out in
5-6 plain lines, what changed since last time, and what to do next.
How many screens share it: the whole journey.

### SH-26 There is no review, summary or finish step, and no "download everything"
Screen(s): app-wide; per-form button `forms/form-tax-return-1040.component.html:18` ("Save as PDF", present in 90 files) | Kind: UX | Severity: High
What the user sees: each tax-return preview has its own "Save as PDF". There is no list of "the forms in your return",
no single download, no instructions on what to do with the PDFs (sign? mail? where?), and no "you are done".
Why it hurts: the journey has no end. The owner already wants a single zip download; beyond that the user needs to be
told which forms make up their return and how to file them, because the app does not file.
Suggested direction: a final "Your return" step: the short list of forms that apply (1040 first), "Download all",
filing instructions, and a clear statement that the user files it themselves.
How many screens share it: the whole journey.

### SH-27 Problems found by Compute are shown as a numbered block of plain text with no links to the screens
Screen(s): `components/app.topbar.ts:254-277,346-350` | Kind: UX | Severity: High
What the user sees: a 32rem dialog "Fix these items first - We can't generate your return until 3 item(s) are fixed: 1.
... 2. ... 3. ... Open the form(s) named above, fix the issue, then try again." with only OK; or "Items to review - We
found 5 item(s) that need review before computing your return: ... Do you want to compute anyway?" with "Compute anyway" /
"Review first".
Why it hurts: the user has to remember the list, close the dialog and hunt for each screen in a 200-item sidebar. The
app already knows where each problem lives - `data/flag-form-links.ts` maps about 950 flag codes to screens and the
checklist uses it for its "Fix" buttons (`forms/form-your-checklist.component.ts:172-189`) - but this dialog does not
use it. "Review first" closes the dialog and goes nowhere. "item(s)" and "form(s)" are placeholder grammar. Must-fix and
can-ignore items are never shown together, grouped or by person; a "compute anyway" list hides behind the must-fix one.
Suggested direction: send the user to the checklist's "Messages from your return" (one list, grouped by person, each
with Fix), or show the same rows in the dialog.
How many screens share it: 2 dialogs, reached from every screen.

### SH-28 While the return is computed the whole screen is blocked under the words "Saving data..."
Screen(s): `service/tax-return.service.ts:351-352,375`; `service/loading.service.ts:11`; `service/calculation-queue.service.ts:20-22,28-29`; `components/loading-overlay.component.ts:12-17` | Kind: UX / Language | Severity: Medium
What the user sees: a blurred full-screen overlay with a spinner pill "Saving data..." for as long as the job runs; the
button also says "Computing...". The job is polled every 2-5 seconds for up to 10 minutes. No progress, no cancel.
Why it hurts: the wording is wrong for what is happening, and the user cannot read or do anything meanwhile. On timeout:
"The calculation took too long, so we stopped waiting for it. Please check your connection and choose Compute return again."
Suggested direction: "Working out your return..." with what is being done; let the user keep reading; no blur.
How many screens share it: every compute.

### SH-29 "Compute return" is jargon, always on, and gives no sign that the result is out of date
Screen(s): `components/app.topbar.ts:40-51`; `styles.scss:906-966`; stale note `forms/form-tax-return-1040.component.html:2-6` (the same banner is in 90 tax-return files) | Kind: Language / UX | Severity: Medium
What the user sees: a navy pill "Compute return" with a calculator icon on every screen from the first minute. After
edits, the only hint that the numbers are old is a banner inside each tax-return preview: "Inputs have changed since the
last computation. Click "Compute return" in the header to refresh."
Why it hurts: "compute", "inputs" and "computation" are engineer words. The button looks equally urgent on the first
empty screen as when everything is ready. Nothing near the button says "last worked out 10:42" or "out of date" although
the service already tracks both (`service/tax-return.service.ts:228,230`).
Suggested direction: "See my result" / "Update my result"; a small state next to it (not yet / up to date / out of date).
How many screens share it: every screen.

### SH-30 The before-compute warning and the after-compute warnings are two unrelated dialogs with different looks
Screen(s): `components/scenario-warnings-dialog.component.ts:13-36` vs `components/app.topbar.ts:262-274` (`p-confirmdialog`, `app.component.ts:27-28`) | Kind: Consistency | Severity: Medium
What the user sees: first "Before we compute - You ticked 2 tax scenarios on Select tax scenarios, but the information
they need has not been entered." with amber rows and buttons "Compute anyway" (outline, left) and "Go to Your checklist"
(navy, right). Then possibly the plain-text "Items to review" confirm with "Review first" / "Compute anyway".
Why it hurts: up to three dialogs in a row (unsaved changes - scenarios - flags) before a result, each with its own
layout, button order and wording for the same choice.
Suggested direction: one pre-check surface; one meaning and position for "go ahead anyway".
How many screens share it: every compute.

### SH-31 The joint-versus-separate comparison lives only on the Form 1040 preview
Screen(s): `forms/form-tax-return-1040.component.html:10`; `components/optimizer-comparison-panel.component.ts:29-110`; other panels `forms/form-filing-status-taxpayer.component.ts:458`, `forms/form-dependent.component.ts:357`, `forms/form-combat-pay-*.component.ts:87` | Kind: UX | Severity: Medium
What the user sees: above the Form 1040 picture, a panel "Compare filing options - joint vs separate" with a table whose
first row is "Total tax (line 24)" and a "Recommendation: file one joint return (married filing jointly)." The
comparison is also run silently on every Compute return (`components/app.topbar.ts:291`).
Why it hurts: a money-saving answer is placed where a married couple will only find it by accident, and it is shown to
single filers' Form 1040 too (the panel is hidden only for dependents). The four comparison/toggle panels each carry
their own styles, headings ("h4") and button looks. "MFS" appears in a heading: "File as married filing separately (MFS)?"
(`components/persistent-mfs-toggle-panel.component.ts:35`).
Suggested direction: surface the recommendation on the result screen and on Filing status; show it only to married users.
How many screens share it: 4 panels on 4 screens.

### SH-32 On the Spouse tab of a joint return, Tax Return shows one grey italic line
Screen(s): `shell/shell.component.ts:1767-1788,851-858` | Kind: UX / Language | Severity: Low
What the user sees: "Spouse is filed jointly on the household return" (or "Dependent is claimed on the parents' return")
as a muted, non-clickable row, in `#98A2B3` (contrast 2.58:1).
Why it hurts: correct but faint and passive; it does not offer the obvious next click (open the joint Form 1040).
Suggested direction: a normal-contrast line with a link "See your joint return".
How many screens share it: 2 tab types.

---

## D. Cross-cutting behaviours

### SH-33 An invisible layer blocks every click during every request
Screen(s): `components/loading-overlay.component.ts:10-17,34-40`; `service/loading.service.ts:13-24`; `service/loading.interceptor.ts:9-17` | Kind: UX | Severity: Medium
What the user sees: for the first 0.4 s of any request nothing visible, but clicks are swallowed (the fixed full-screen
layer is in the page whenever a request is running; it only becomes visible after 400 ms). After that a blurred backdrop
and "Loading data..." or "Saving data...", held for at least 0.3 s.
Why it hurts: a quick user's click on the next sidebar item right after Save can vanish with no feedback. The shell fires
5 reads on every data change (`shell/shell.component.ts:2538-2545`, marked side-loads), plus last-page saves that skip
the overlay. The trailing "..." and the word "data" are generic; the blur makes every save feel heavy.
Suggested direction: block only the control that was pressed; show progress in place (the Save button already says "Saving...").
How many screens share it: every screen.

### SH-34 Save feedback is a banner inside each screen; the app has no shared "saved" signal
Screen(s): `components/status-banner.component.ts:8-11` (112 uses in forms); `components/form-actions.component.ts:45-48` | Kind: UX / Consistency | Severity: Medium
What the user sees: Save is at the bottom of the screen (a pale blue secondary-looking button, `:76`); the result is a
coloured banner placed by each screen, usually at the top of the card. No toast component is used anywhere (0 uses).
Why it hurts: on long screens the banner can be off-screen when Save is pressed at the bottom (not seen live; depends on
each screen's scroll handling). Save - the action that protects the user's work - is styled weaker than Next.
Suggested direction: confirm next to the button ("Saved 10:42"), same place on every screen; consider saving on Next.
How many screens share it: about 106 screens with the bar.

### SH-35 Unsaved-changes dialog: good behaviour, three equal choices
Screen(s): `components/unsaved-changes-dialog.component.ts:15-30,45-47`; asked from sidebar, tabs, Prev/Next, Compute (`shell/shell.component.ts:2311-2356`, `components/app.topbar.ts:232`) | Kind: UX | Severity: Low
What the user sees: "Leave without saving? - You have changes on this screen that are not saved. Save them before you
go, leave without them, or stay here." Buttons "Stay", "Leave" (red outline), "Save" (navy). Focus is trapped, Escape = Stay.
Why it hurts: this is one of the best-built pieces of the shell. Two notes: "Save" here means "save and go", which the
label does not say; and the need for the dialog at all comes from manual Save (SH-34). It is drawn by hand rather than
with the PrimeNG dialog the other dialogs use, so its corners (0.75rem vs 16px), title size (1.1rem vs 1.5rem) and
button height differ from them.
Suggested direction: "Save and continue" / "Discard changes" / "Keep editing"; one dialog style.
How many screens share it: all screens with Save.

### SH-36 Idle sign-out after one hour comes without warning and without explanation
Screen(s): `service/inactivity.service.ts:43-73`; `app.settings.ts:1` | Kind: UX | Severity: Medium
What the user sees: after 60 minutes with no mouse or key activity the page becomes the sign-in page. No "You'll be
signed out in 2 minutes", no "You were signed out because..." on the sign-in page. Anything typed and not saved is gone.
Why it hurts: gathering tax papers means long pauses. Coming back to a bare sign-in page (then password + texted code)
with lost entries is a strong reason to give up.
Suggested direction: a countdown with "Stay signed in"; a line on the sign-in page saying what happened; save drafts first.
How many screens share it: every screen.

### SH-37 Laptop widths: what the code implies at 1366, 1440 and 1920
Screen(s): `shell/shell.component.scss:2,51,186-191,369`; `styles.scss:760-771`; `auth/auth-shell.component.ts:57,62,69,104,168`; `components/mobile-warning.component.ts:95-102` | Kind: UI | Severity: Medium
What the user sees (estimates from CSS):
- 1366: content column 1046px (998px inside padding). The person-tab row holds tabs plus three action buttons in one
  flex row; with a spouse and two or three dependents it will wrap or crowd.
- 1920: the top bar's inner block is capped at 1400px and centred (`styles.scss:763-765`) while the content area is
  1600px wide and left-aligned with 24px padding - the page title and the right-hand buttons are inset about 100px from
  the edges of the content below them.
- Sign-up at 1366x768: brand + heading + 5 rows of boxes + hints + tick + button + 60px page padding + footer adds to
  roughly 1000px or more, so "Create account" is below the fold.
- Auth hero: fixed 42% width with 4.4rem padding and a 3rem headline; hidden under 900px.
- Any window 1024px wide or less (for example half of a 1920 screen = 960px) opens a modal "Best on a larger screen -
  TaxBeans is designed for desktop and laptop use..." with "Continue anyway". The shell also still carries a 767px
  stacked layout (`shell.component.scss:406-411`) although phones are out of scope.
Why it hurts: the 1400 cap and the two-column auth page were designed at one width; side-by-side windows are a normal
laptop habit when copying numbers from a PDF.
Suggested direction: one content max-width shared by top bar and content; test the tab row with 5 people; make the
narrow-window message a thin banner, not a blocking modal.
How many screens share it: every screen.

### SH-38 Failure states: mostly plain and good, with a few silent ones
Screen(s): `service/load-failure.service.ts:277-278`; `components/form-actions.component.ts:26-28`; `service/account-check.interceptor.ts:18-37`; `shell/shell.component.ts:1374-1417,2496-2498`; `components/update-banner.component.ts:11-15` | Kind: UX | Severity: Low
What the user sees: good - "Your saved answers for this screen couldn't be loaded, so it can't be saved now - saving
would replace them. Reload the page to try again." (Save is switched off); "A new version of TaxBeans is available. Save
what you're working on, then reload." Silent - if the returns list or the computed return fail to load at start, only
the console is told (`:1410-1417`); a failed dependent delete likewise (SH-21). Generic - "Unable to compute tax return."
(`service/tax-return.service.ts:371`), "Please review the flags before computing the tax return." (`:496`) - "flags" is
an internal word.
Why it hurts: silent start-up failures leave Tax Return previews blank with the misleading "No computed return yet".
Suggested direction: one visible "We couldn't load X - Try again" pattern; drop "flags" from user text.
How many screens share it: app-wide.

### SH-39 Placeholder and leftover UI that a customer would see
Screen(s): `components/app.topbar.ts:59,116` (bell badge); `:32-39` + `service/year-scope.service.ts:32` (year list); `app.component.html:1-12`, `components/dashboard/*` (unused); `service/layout.service.ts:23-28` | Kind: Trust / UX | Severity: Medium
What the user sees: the bell always shows a badge "10" (`unreadCount = 10`, never updated) while the dialog may say
"There are no messages at this point."; the bell's label is "Notifications" but the dialog is titled "Messages". A
"2026" drop-down with one option sits beside Compute return. The footer shows "Tax Year 2026 | Built Dec 10, 2026 09:14"
(`components/app.footer.ts:12-14`) and the profile menu ends with a build-version line (`components/app.topbar.ts:171`).
Why it hurts: a false "10 unread" on a tax site looks like a bug or a nag. A one-choice drop-down invites clicking for
nothing. Build stamps are for developers. (Not user-visible but worth cleaning: a starter-template dashboard file with
`sales-trend-widget`, and a layout service still set to "emerald".)
Suggested direction: real unread count or no badge; show the year as text; move build info to an "About" line.
How many screens share it: every screen.

---

## E. Visual system as coded

Counts are from a script over all non-test `.ts`, `.scss`, `.html` under `src` (317 component files, 44 `.scss` files).
"Chrome" = shell, components, auth, account, payment, support, messages, services and `styles.scss`; "input and statement
screens" = `forms/` without the tax-return previews.

| Measure | Chrome | Input and statement screens | Tax-return previews |
|---|---|---|---|
| Distinct hex colours | 109 | 159 | 41 |
| of which greys / near-neutrals | 47 | 61 | 20 |
| of which blues | 20 | 41 | 9 |
| of which reds / oranges / greens | 15 / 10 / 7 | 14 / 14 / 17 | 2 / 6 / 0 |
| Distinct `font-size` values | 42 | 90 | - |
| Distinct `border-radius` values | 29 | 20 | - |
| Distinct `box-shadow` values | 27 | 21 | - |
| `outline: none` / `outline: 0` | 10 | 78 | 47 |
| `:focus-visible` rules | 11 | 15 | 1 |

Chrome plus input screens together: **204 distinct hex colours, 79 greys, 47 blues, 23 reds, 19 greens, 17 oranges**.

### SH-40 There are no design tokens; three palettes are mixed
Screen(s): `styles.scss:14-27` (the only variables), every component style block | Kind: Consistency | Severity: High
What the user sees: text black is `#111111` (1,086 uses), `#111827` (320), `#0f172a` (56), `#101010`, `#101828`,
`#0f1724`, `#1f2937`, `#000000` (147). Muted text is `#475569` (144), `#64748b` (83), `#6b7280` (53), `#7b8087` (32),
`#475467`, `#667085`, `#7c7c7c`, `#98a2b3`. Borders are `#e2e8f0` (84), `#d7dee7` (53), `#e5e7eb` (40), `#E4E7EC`,
`#D0D5DD`, `#cbd5e1`. Error red is `#b91c1c` (81), `#991b1b`, `#dc2626`, `#B42318`, `#D92D20`, `#c70026`, `#cf4a4a`.
Action blue is `#3538cd` (97), `#2563eb` (59), `#23305a` (54), `#000c8f` (54), `#0369a1`, `#1e40af`.
Why it hurts: these are three families in one app - the "Figma" set (`#111111`, `#23305A`, `#3538CD`, `#E4E7EC`,
`#98A2B3`), Tailwind slate (`#0f172a`, `#475569`, `#64748b`, `#e2e8f0`) and Tailwind gray (`#111827`, `#6b7280`,
`#e5e7eb`). The only CSS variables declare a **teal** primary `#0ea5a4` and a **purple** accent `#7c3aed`
(`styles.scss:15-18`) that match neither the navy nor the indigo actually used, and they still colour the loading
spinner (`components/loading-overlay.component.ts:65-66`) and the gradient on `.p-button-primary` (`styles.scss:1221-1226`).
Since brand colours may change, every one of these hard-coded values is a place to edit by hand.
Suggested direction: about 12 colour tokens (text 3, surface 3, border 2, brand 2, success / warning / danger with a
tint each) as CSS variables, fed into the PrimeNG preset; replace literals in passes.
How many screens share it: all.

### SH-41 Styling is local: 215 components carry their own style block (16,641 lines)
Screen(s): top offenders `forms/form-1095-c.component.ts` (847 lines of styles), `form-1095-b` (628), `form-1095-a` (493), `form-5498` (421), `form-pension-annuity-income-spouse` (371) / `-taxpayer` (365), `form-ira-income-taxpayer` (354) / `-spouse` (353), `form-rrb-1099-r` (349), `form-medicaid-waiver-spouse` (313) | Kind: Consistency | Severity: High
What the user sees: small differences everywhere - the same kind of box, note or button drawn slightly differently.
Why it hurts: 215 of 317 components (68%) have an inline `styles:` block: 158 input/statement screens, 30 chrome, 26
tax-return previews. Taxpayer and spouse twins each carry a separate 350-line copy. Inline `style=` attributes are few
(128 in 67 files; worst `form-w-2-pr` 13, `form-schedule-k1-1120s` 11, `form-adoption-expenses.html` 10) - the problem
is copied blocks, not inline attributes. `styles.scss` (1,408 lines) then fights back with `!important` overrides aimed
at named screens (`styles.scss:1009-1012`: "using !important to guarantee they win").
Suggested direction: move the shared patterns (card, section, question row, note, warning, table, dialog, button) into
one stylesheet; delete local copies as screens are reviewed.
How many screens share it: 215 components.

### SH-42 Type: two web fonts loaded from Google at run time, 42 sizes in the chrome alone
Screen(s): `styles.scss:2,33,39-42`; sizes across components | Kind: UI / Trust | Severity: Medium
What the user sees: body in DM Sans, headings in Sora; text sizes of 0.6, 0.62, 0.65, 0.68, 0.7, 0.72, 0.75, 0.78, 0.8,
0.85, 0.875, 0.9, 0.92, 0.95, 1, 1.05, 1.1, 1.15 ... rem. The commonest are 0.85rem (259 uses) and 0.875rem (200) - two
sizes 0.4px apart used for the same role. Sidebar links are 0.8rem, sidebar descriptions 0.72rem, the bell badge 0.65rem.
Why it hurts: no scale; much of the interface text is 12-13.6px, small for long reading sessions on a laptop. The fonts
come from `fonts.googleapis.com` by `@import`, which blocks first paint and sends each visitor's address to a third
party from a page that handles Social Security numbers. Dialog headings are `h2` at 1.5rem while screen headings are `h3`.
Suggested direction: 6 sizes (12 / 14 / 16 / 18 / 24 / 32), 14-16px for body; host the fonts with the app.
How many screens share it: all.

### SH-43 Buttons: at least eight separately drawn button families and two meanings for "primary"
Screen(s): `styles.scss:906-966` (`.compute-btn` gradient pill); `components/form-actions.component.ts:65-81` (`.fa-btn` 4 kinds); `components/unsaved-changes-dialog.component.ts:43-47` (`.ucd-btn`); dialogs `.btn-primary / .btn-secondary / .btn-link` re-declared in payment, account, support, messages and scenario dialogs; `auth/auth-sign-up.component.ts:103` (`.submit-btn`); `components/mobile-warning.component.ts:46` (`.mw-btn`); `components/update-banner.component.ts:23` (`.update-reload`); PrimeNG `pButton` (`styles.scss:1221-1230`, 0.85rem corners) | Kind: Consistency / UI | Severity: Medium
What the user sees: corner radii of 6px, 8px, 0.5rem, 0.85rem and full pill; heights of 2.5rem, 2.6rem and padding-set;
the main action is navy solid in dialogs and on Next, a navy gradient pill for Compute, indigo for Reload, and theme
teal/green for `pButton` on sign-in, Verify, "Upload statement" and the comparison panels. On the Prev/Save/Next bar,
Next (navigation) is the solid navy button and Save (the action that keeps the work) is pale blue; Next turns indigo on
hover while dialog primaries turn darker navy.
Why it hurts: the user cannot learn "the dark button is the one to press".
Suggested direction: four variants (primary, secondary, quiet, danger), one size, one radius, defined once.
How many screens share it: all.

### SH-44 Radii, shadows and spacing have no scale
Screen(s): app-wide | Kind: UI | Severity: Low
What the user sees: cards and panels at 0.5rem, 0.6rem, 0.75rem, 12px, 16px and 1rem corners; 27 different shadows in
the chrome, including the same shadow written with and without spaces. Spacing is typed per rule in rem (0.25, 0.35,
0.4, 0.5, 0.6, 0.65, 0.75, 0.85, 0.875, 1, 1.25, 1.5 ...); there is no spacing variable.
Why it hurts: gaps between sections and boxes differ screen to screen for no reason the user can see.
Suggested direction: radius 4 / 8 / 12 / pill; two shadows (raised, overlay); spacing in steps of 4px.
How many screens share it: all.

### SH-45 Icons: one icon set, used as decoration with repeats
Screen(s): `styles.scss:1` (PrimeIcons); `shell/shell.component.ts:958-1199` | Kind: UI | Severity: Low
What the user sees: every sidebar link has a grey icon. `pi-heart` marks Medicaid waiver payments, Adoption expenses,
HSA, Premium tax credit and Small employer health insurance credit; `pi-wallet` marks five income items; `pi-home` five
items; `pi-bolt` four; every tax-return form has the same `pi-file-pdf`. Tax Return's section icon is a percent sign;
Deductions uses a custom mask icon.
Why it hurts: icons that repeat do not help anyone find an item; at `#98A2B3` on white (2.58:1) they are barely visible.
Suggested direction: icons on sections only; status ticks where the icons are now.
How many screens share it: every screen.

**Consistency verdict.** The shell's own parts are each carefully made, but there is no shared system under them: 0
colour, type or spacing tokens in use; 204 hex colours where about 15 would do; 79 greys; 8 button families; 68% of
components with private styles; one theme variable set (teal / purple) that contradicts the colours on screen. A brand or
colour change today means editing several hundred literals in more than 200 files.

---

## F. Accessibility from code

### SH-46 Landmarks and headings: no h1, no skip link, about 130 sidebar buttons ahead of the content
Screen(s): `shell/shell.component.ts:308,347,350,840` (aside, header, main, footer); `components/app.topbar.ts:30` (title is a `div`); `auth/auth-shell.component.ts:13,24` | Kind: A11y | Severity: Medium
What the user sees / hears: the signed-in page has `aside`, `header`, `main`, `footer` - good - but the sidebar is not
a `nav` and has no label; the page title is a `div`; screens start at `h3`, dialogs at `h2`, panels at `h4`. No skip
link. The sidebar comes first in the page, so a keyboard user tabs through every visible link (about 130 on first load)
before reaching the form. The auth pages have an `h1` but no `main`.
Why it hurts: slow for keyboard users, confusing for screen-reader users navigating by headings.
Suggested direction: skip link; `nav aria-label`; one `h1` per screen; a shorter list fixes the tab count.
How many screens share it: all.

### SH-47 State is not exposed to assistive technology in the navigation
Screen(s): `shell/shell.component.ts:322-326` (section toggles), `:352-380` (tabs), `:860-872` (links), `:342` (resizer); `components/help-modal.component.ts:10-21` | Kind: A11y | Severity: Medium
What the user hears: section buttons with no `aria-expanded`; the open link with no `aria-current`; person tabs with no
selected state; "Resize sidebar" separator that cannot be focused; the help pop-up (used from many screens) is a plain
`div` overlay with no `role="dialog"`, no focus move, no focus trap and no Escape key (compare the unsaved-changes
dialog, which has all four, `components/unsaved-changes-dialog.component.ts:17,71-109`). The Get started steps do set
`aria-current="step"` (`components/get-started-steps.component.ts:24`).
Why it hurts: the "where am I / what is open" information is carried by colour alone.
Suggested direction: add the four attributes; build help on the same dialog base as the others.
How many screens share it: all.

### SH-48 Focus and contrast
Screen(s): `styles.scss:1176-1186` (boxes: `outline: none`, border colour only); `shell/shell.component.scss` (no focus rule at all for sidebar links, section titles, person tabs); contrast pairs below | Kind: A11y | Severity: Medium
What the user sees: text boxes show focus only as a 1px border turning indigo on a background turning white. Sidebar and
tab buttons fall back to the browser's default ring; other controls draw a custom 2px `#3538CD` ring - two looks.
Measured contrast (WCAG formula): sidebar link `#7B8087` on white 3.98:1; sidebar icons, descriptions, info rows and
placeholders `#98A2B3` on white 2.58:1 (2.46:1 on the grey box fill); sign-up hint `#7c7c7c` 4.17:1. Passing: `#475467`
7.69:1, active link 11.58:1, Save label 7.32:1.
Why it hurts: three everyday text colours fail the 4.5:1 minimum; placeholder examples are close to unreadable.
Suggested direction: nothing lighter than `#667085` (4.97:1) for text; one 2px focus ring everywhere, including boxes.
How many screens share it: all.

### SH-49 Live announcements exist for banners but not for navigation or compute results
Screen(s): `components/status-banner.component.ts:9`; `components/loading-overlay.component.ts:14`; `components/app.topbar.ts:228-308` | Kind: A11y | Severity: Low
What the user hears: save and error banners announce (role status / alert); the loading pill is a polite live region
that is created with its text already in it on every request. Opening a screen from the sidebar moves no focus and
announces nothing; a finished compute announces nothing (SH-25). Auth errors are silent (SH-8).
Why it hurts: a screen-reader user cannot tell that the main area changed or that the return is ready.
Suggested direction: move focus to the new screen's heading on navigation; announce "Your result is ready".
How many screens share it: all.

---

## G. Trust and money moments

### SH-50 The user is asked to pay before seeing any result, and the dialog shows no price
Screen(s): `components/app.topbar.ts:246-249,282-285,294-297`; `payment/payment-dialog.component.ts:24-58`; `service/tax-return.service.ts:360-363` | Kind: Trust / UX | Severity: High
What the user sees: the first click on "Compute return" (server answers 402) opens a dialog titled "Payment" with two
tabs, "Enter code" and "Pay by card". Tab one: "Enter the 8-character access code provided to you." with buttons "Not
now" and "Pay now". There is no price, no description of what is bought, no refund or guarantee wording, no receipt.
Why it hurts: after an hour of data entry the user meets a paywall with no amount and no preview of their refund - the
strongest reason to pay is withheld. "Pay now" on a code box is the wrong verb. After success the dialog says "Access
unlocked." in the same grey message style it uses for errors (`:97`, one `.payment-message` class), does not close, and
does not run the compute the user asked for - they must close it and press Compute return again.
Suggested direction: say the price and what it covers on the start screen; let the user see the result (or at least the
headline number) before paying; resume the compute automatically after payment.
How many screens share it: 1 dialog, reached from every screen.

### SH-51 "Pay by card" is a demo that takes a full card number and CVV in plain boxes
Screen(s): `payment/payment-dialog.component.ts:60-95,239-244` | Kind: Trust | Severity: High
What the user sees: a card picture, boxes for Cardholder name, Card number, Card expiry and CVV, and "Pay now"; pressing
it shows "Card ending in **** 1234 captured (demo only - no charge made)." and unlocks nothing.
Why it hurts: a customer who types real card details into a form that then says "demo only" will not trust the site
again. Card data typed into the app's own boxes also raises card-industry compliance questions that a hosted payment
page avoids. No "secure payment" wording, no processor name, no padlock or card-network marks (only a drawn VISA /
Mastercard shape).
Suggested direction: hide the tab until a real hosted checkout is wired in.
How many screens share it: 1.

### SH-52 Almost no security or privacy reassurance where personal data is entered
Screen(s): signed-in footer `components/app.footer.ts:11-15`; shell; Identification entry | Kind: Trust | Severity: Medium
What the user sees: inside the app there is no privacy link, no terms link, no "how we protect your information", no
company name or contact. The footer is "Tax Year 2026 | Built <date>". The good parts are invisible as benefits: two-step
sign-in on every session, one-hour idle sign-out, re-entering the password before changing the phone
(`account/account-dialog.component.ts:109`).
Why it hurts: the app asks for SSNs, bank routing numbers and last year's return upload; competitors state encryption
and privacy at exactly those points.
Suggested direction: footer with Privacy, Terms, Security, Contact; one short reassurance line beside SSN, bank and upload fields.
How many screens share it: all signed-in screens.

### SH-53 Support is a message box hidden in the profile menu
Screen(s): `components/app.topbar.ts:61-69,148-152`; `support/support-dialog.component.ts:36-57` | Kind: Trust / UX | Severity: Medium
What the user sees: person icon - "Support" - a dialog "How can we help? Tell us what's going on and we'll get back to
you." with Subject and Message; then "Thanks - we've received your request. A member of our support team will respond
shortly. We'll reach you at the contact information on your account." and a reference.
Why it hurts: help is two clicks deep behind an icon labelled "Profile menu"; there is no help entry on the screen
itself, no searchable help, no email / phone / hours, no promised response time, and the request does not record which
screen the user was on. Replies arrive under the bell ("Messages"), which carries the false badge (SH-39).
Suggested direction: a visible "Help" button in the top bar; attach the current screen automatically; state response time.
How many screens share it: all.

### SH-54 Account dialog: clear copy, one mislabelled button
Screen(s): `account/account-dialog.component.ts:75-148` | Kind: Language | Severity: Low
What the user sees: "Profile settings" with First name, Last name, Email (read-only, "This is the email you sign in
with."), Phone ("+15551234567" as the example, while sign-up showed "(555) 555-1234"), and a button "Save changes" whose
id is `account-send-code-btn` - it does not save; it starts a password + texted-code check.
Why it hurts: two phone formats for one field; "Save changes" followed by two more steps feels like a failed save.
Suggested direction: "Continue" with "We'll confirm it's you first"; one phone format.
How many screens share it: 1.

---

## H. Options for a better navigation model (analysis only)

What the code already gives us, whichever model is chosen:

- **An "About your year" picker exists**: "Select tax scenarios" - more than 100 plain-language situations in 13 categories
  with search (`forms/form-tax-scenarios-select.component.ts:25-49`), each mapped to statement ids and screen ids
  (`data/tax-scenarios.ts:22-32`, `scenarioFormLinks` at `:739`).
- **A progress engine exists**: "Your checklist" works out Done / Incomplete / Not started for the personal screens (with
  "Still needed: ..."), entered counts for statements, Started for topic screens, and live problems from the server with
  a Fix link each (`forms/form-your-checklist.component.ts:79-195`, `data/flag-form-links.ts`, about 950 codes).
- **A flat Prev/Next list exists**: `FormNavigationService.personalOrder` (`service/form-navigation.service.ts:13-36,75-93`),
  and 106 screens already render the shared Prev / Save / Next bar.
- **The return-form gates exist in comments**: each `if (true /* original condition */)` in
  `shell/shell.component.ts:1808-2245`.
- **Cross-person opening exists**: `openForPerson`, `openForDependent`, `openLinked` + "Back to ..." (`service/form-navigation.service.ts:44-73`).
- **Last-page restore exists** on the server (`service/last-page.service.ts`).

What will cost money whichever model is chosen:

- The sidebar is built from six hard-coded arrays and re-sorted A-Z (`shell.component.ts:958-1199,1462-1468`); items have no status, group or order field (`:2811-2822`).
- The shell template is one `*ngIf` per screen in a single 2,860-line component (`:428-837`) and there is one route - no per-screen address, no lazy loading.
- "Complete" is defined only for the 6 personal screens; the other 95 or so input screens only know "started".
- Taxpayer and spouse are separate ids (and often separate components) for the same topic.
- Statement screens use their own toolbar, not the Prev/Save/Next bar.
- The end-to-end tests select sidebar links by `data-form-id` and expand sections by name; any change to what is listed breaks many specs.

### Model A - Keep the list, tailor it, add ticks
The sidebar stays, but shows only: the personal screens, the user's documents, and the topics their ticked situations
point to - in a hand-set order - with a status mark on each (empty circle / half / tick / warning) and a section count
("Incomes 2 of 3"). A "Show all topics" switch reveals the rest; search finds anything. Tax Return shows only the forms
in this return, 1040 first.

- For: smallest change in habit and in code; fixes SH-13, SH-14, SH-15 and half of SH-17 directly; power users lose nothing.
- Against: still a list - it does not tell a first-timer what to do next or when they are finished; depends on the user
  ticking the right situations (a missed tick hides a needed screen, so the escape switch and the flag links must always
  reach hidden screens).
- Cheap because: the situation-to-screen map, the statement tailoring, the checklist's status logic and the commented
  gates are all there; the filter is one function over `getMenuSections()`.
- Expensive because: status must be supplied for about 95 screens that only know "started"; a real order must be written
  for about 110 items; `isKnownForm` / last-page restore and every e2e sidebar selector assume the full list.
- Rough size: small to medium.

### Model B - Guided step-by-step flow over the same screens
One screen at a time with Back / Continue, a stage bar on top (About you - Your documents - Your year - Review - Your
return), the sidebar reduced to an outline of stages that fills with ticks. The path is built from the situations picked
up front; "I'm not sure" answers pull topics in.

- For: best for the stated customer (not a tax person, will not remember form numbers); gives a clear start and end;
  fixes SH-10, SH-16, SH-25, SH-26 by construction.
- Against: the existing screens are long, multi-section forms, not single questions - walking them one after another is
  a guided *list*, not a true interview; turning them into question-by-question steps is a rewrite of the input screens
  (the pension screen alone has 16 or more internal "screens"). Couples and dependents multiply the path. Experienced
  users feel slowed unless they can still jump.
- Cheap because: the flat order service and the shared Prev/Save/Next bar already exist on 106 screens; extending the
  order from 11 ids to "the user's list" is small.
- Expensive because: there are no per-screen addresses, so browser Back inside a flow needs routing work first; "this
  step is done" is undefined for most screens; statement screens are outside the bar; taxpayer / spouse twins need one
  path each or merging.
- Rough size: medium at screen level; very large at question level.

### Model C - Home with a checklist and section cards
The signed-in app opens on "Home": a result card (refund or amount owed once worked out, "out of date" when inputs
changed), 4-5 cards - About you, Your documents, Income and deductions, Review and fix, Your return - each with a count
and a next action, and the live "things to fix" list. Each card opens its screens; every screen has "Back to home" and
"Next in this section". The sidebar becomes a compact outline or is hidden by default.

- For: gives the missing "what is left / done" view and a place for the result, the payment explanation, the
  joint-versus-separate advice and "Download all"; works for both first-timers (follow the next action) and returners
  (jump straight to a card); fixes SH-17, SH-25, SH-26, SH-27, SH-29, SH-50 in one place.
- Against: one more level between the user and a screen; needs a household view (today the checklist is per person tab - its inputs are bound per tab at
  `shell/shell.component.ts:509-511`); status that is not kept between sessions must be recomputed on
  every visit (several reads).
- Cheap because: "Your checklist" already is 70% of this screen - four groups, bars, statuses, Fix links; the result
  numbers are already in the loaded computation; the comparison panel is a ready component.
- Expensive because: rolling three person tabs into one household view; a real "complete" rule per topic; start page and
  last-page logic change (`shell.component.ts:2363-2393`).
- Rough size: medium.

### Recommendation
**C as the home, A for the sidebar, and a light version of B for movement** - in that order of delivery:

1. Promote "Your checklist" to a Home screen and add the result card, the next-action button, the fix list and (later)
   "Download all". This answers "where am I, what is left, what is my number" without touching any input screen.
2. Tailor the sidebar from the ticked situations, set a real order, restore the return-form gates with Form 1040 first,
   add ticks, keep "Show all topics" and search.
3. Extend Prev/Next from the current 11 screens to the user's tailored list so "Continue" never dead-ends, ending on
   the result step. Do not attempt question-by-question interviews now; shorten the long screens with their existing
   gates instead (other reviewers cover that).

Two enabling jobs should come first because all three models need them: per-screen addresses (SH-22) and a status value
for every screen (SH-17).

---

## Top 10 issues

1. **SH-25** After computing, nothing tells the user the result; refund / amount owed exists only as a line on the Form 1040 picture.
2. **SH-13** About 205-210 sidebar items for a filer who needs about 12; the situations picker does not shorten the list.
3. **SH-16** Prev / Next covers 11 screens in A-Z order and dead-ends on "Third party designee"; about 95 screens have no Next.
4. **SH-50** Paywall at first compute with no price and before any result; "Pay now" on a code box; compute not resumed.
5. **SH-26** No review / finish step, no list of "your forms", no single download, no filing instructions.
6. **SH-27** Compute problems shown as numbered plain text with no links, although the flag-to-screen map exists.
7. **SH-2 / SH-51** Dead Privacy / Terms links behind a required "I agree" tick; a demo card form that takes real card numbers.
8. **SH-14 / SH-15** Tax Return open by default with about 118 forms, Form 1040 fourth; every section A-Z (Identification fourth, Employment eleventh).
9. **SH-17** Progress exists on one screen only (step 5 of set-up); no ticks in the sidebar; not kept between sessions.
10. **SH-40 / SH-41** No design tokens: 204 hex colours, 79 greys, 8 button families, 215 components with private styles, a teal theme variable under a navy interface.

## Not covered

- Nothing was seen in a browser: real pixel layout at 1366 / 1440 / 1920, which CSS rule wins for `pButton` colour,
  scroll positions after Save, wrap of the person-tab row, and the sign-up page height are estimates from CSS.
- The inside of input screens, statement screens and tax-return previews (question wording, section order, field
  layout, the statement toolbar and upload flow, Print / "Show all fields") - other reviewers. They are mentioned here
  only where they shape the journey.
- `admin/support-dashboard` and the support-staff role.
- The four comparison / toggle panels were read for placement and headings only, not line by line.
- `service/unsaved-changes.service.ts` (455 lines), `service/load-failure.service.ts` (320) and
  `service/multi-return.service.ts` were read for user-visible text and entry points, not for logic correctness.
- Backend behaviour behind the 402 licence check, message delivery and the support queue.
- Screen-reader and keyboard behaviour was inferred from markup, not tested with assistive technology.
- Exact count of Tax Return items shown (115-120) depends on run-time lists (Forms 1116, 4852, 8862 statement); the
  figure is from counting add sites in the code.
