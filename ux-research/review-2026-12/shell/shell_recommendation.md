# TaxBeans shell: analysis and recommendation (2026-12-11)

Analysis only; nothing in the application was changed. The pictures are in `shell-concept.html` (published page).
Statement screens and tax return forms keep their layout; brand and colours are still open.

## What the shell must do, and how it does today
| Job | Today | Proposed |
|---|---|---|
| Where am I, what is left | One checklist screen, step 5 of set-up; no marks in the sidebar | Home shows household progress; every stage and form has a status mark |
| What applies to me | Every form listed for everyone, A to Z (254 items; a one-W-2 filer needs about 12) | List built from "What happened in 2026?" and the documents on file; search and "Show all topics" reach the rest |
| Who am I working on | Tab row; "Delete selected" beside "Add dependent"; married status creates no spouse | "Who is on this return" owns people; a person switch in each form header |
| What is my result | Lines on Form 1040; one sentence on the 9th screen under Applications | Result chip on every screen and a result card on Home, each saying if it is up to date |
| What is wrong | Numbered text block after Compute return | Review stage with four levels, a count in the navigation, Fix lands on the field |
| How do I move on | Prev/Next on 11 screens | Back / Save / Save and continue on every form, along the user's own list |
| How do I finish | Nothing | "Your return" (forms in the return, one download) and "Finish" (how to file) |
| Help and trust | 1,349 help icons; support in the profile menu; dead legal links | Help in the top bar with search, a help panel beside the form, working legal links |

## Today's shell - main problems
1. Sections sorted A to Z; Employment is 11th of 37 in Incomes; 13 items there are not income.
2. Tax Return open by default with 113 forms as bare numbers; Form 1040 is fourth.
3. Two bottom sidebar buttons do nothing. The bell always shows 10 with invented messages. A build date in every footer.
4. The big title is the section name, not the screen.
5. Compute return finishes with no message, number or next step; the page is blurred under "Saving data..." during requests.
6. Delete sits beside Add and does not say what it deletes.
7. "Show all fields" (debugging) on all return forms.
8. Sidebar 320 px wide, about 13 windows tall when open; one web address for the whole app (Back and bookmarks do not work).

## New structure
Home, then six stages in working order (count = what a single W-2 filer sees):
1. About you (3): who is on the return, your details, what happened in 2026
2. Your documents (1): upload or type, plain names
3. Income (1): only topics that apply
4. Deductions and credits (1): business / farm / rental / foreign topics in their own groups, shown only when relevant
5. Payments and refund (1)
6. Review and finish: review, your return, how to file
- Carryovers become one conditional question. Spouse and dependents are not separate menus: one household list, with a
  person switch on forms filled per person.

## The frame (every signed-in screen)
- Top bar: brand, tax year, result chip (refund / amount owed, "up to date" or "out of date", click to update - replaces
  the Compute return button), Find a topic, Help, account.
- Stage rail (about 240 px, collapsible, state remembered): six stages with status mark and count; only the open stage
  shows its topics; "Show all topics" at the bottom.
- Content column (max about 840 px): breadcrumb, plain title (form number second), content.
- Action bar: Back, Save, Save and continue, a quiet "Saved" time, and where Continue goes.
- Side panel (optional, about 300 px): help for this screen, "on this page" for long forms, where a value came from.
- Footer: Privacy, Terms, Security, Contact support. No build date.

## Screens the shell adds or reshapes
- Home: result card, next step, what is left, things to fix, people on the return. Built from today's checklist.
- Input form template: plain title, person switch, one purpose line, "from your documents" block, gradual reveal,
  "less common situations" row, result line, action bar, on-this-page list.
- Who is on this return: one row per person with status and verdict; Remove on the row with a named confirmation;
  filing status worked out from facts and shown as a suggestion.
- Your documents: plain name first; whose document; upload result with boxes to check; same action bar; a picker with
  search, common group, descriptions and pictures.
- Review: four levels; Fix lands on the field with a way back; per-item confirm with a record and undo.
- Your return: only forms in the return, Form 1040 first, then schedules, then other forms; combined PDF as the main
  download, zip beside it; plain summary; one header per form; trace an amount to its source.
- Finish: print-and-mail steps now, sign and send later. Open point: substitute-form audit of printed forms.

## Shared behaviour
Saving: quiet "Saved" time, no page block. Calculating: after saves or on the chip, page stays usable. Unsaved changes:
keep the dialog, make "Save and leave" primary. An address per screen. Idle sign-out with a warning. One failure pattern
with "Try again". No bell until real messages exist. Price stated up front, payment at Finish. Home as the default
screen. One heading per screen, skip link, focus moved on navigation.

## Laptop widths
1366: rail 240 + content up to 840 + margin. 1440: rail 240 + content 840 + side panel 300. 1920: the same, centred.
Statements and return forms may use a wider column. First question within the first window at 1366 x 768.

## Shell rules
1. One frame for every signed-in screen.
2. Every screen has its own address and one plain title.
3. Navigation lists only what applies, in working order; nothing is sorted by alphabet.
4. Every stage and topic shows one of four states.
5. The result is visible everywhere and says whether it is up to date.
6. There is always a next step; Continue never dead-ends.
7. People are managed in one place; Remove is never beside Add.
8. Problems appear at the field, on the topic, in the rail and in Review, from one source.
9. Names are plain words; a form number comes second.
10. Nothing a customer sees is a placeholder or debugging aid.
11. Saving and calculating never block the whole page.
12. Shared values for colour, type, spacing and buttons.
13. Help, support and legal pages reachable from every screen.

## Order of work (suggested; nothing built)
1. Enabling: an address per screen; a status value for every form.
2. Home and the result. 3. The rail (stages, order, status, tailoring, return forms in the return).
4. Movement (Back / Continue everywhere, statements included). 5. People. 6. Review. 7. Your return and Finish.
Cheaper than it looks: scenario map, checklist statuses, about 950 problem-to-form links, shared action bar on 106 forms.
Costly: one 2,860-line shell component with one route, six hard-coded menu lists, separate spouse copies, tests tied to
today's sidebar.

## Decisions for the owner
1. Are the six stage names right?
2. Replace Compute return with a result chip that updates after saves?
3. Hide topics that do not apply by default, with "Show all topics" as the escape?
4. One household menu with a person switch, instead of a menu per person?
5. Help beside the form, or in a pop-up?
6. Payment at Finish, with the price stated up front?
7. Combined PDF as the main download, zip beside it?
