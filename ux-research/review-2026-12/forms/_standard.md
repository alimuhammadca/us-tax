# Target standard for user input forms (draft 1, 2026-12-11)

Every per-form recommendation must move the form TOWARD this one standard, so that all input forms end up consistent.
Cite the rule ids (S1...) in findings. If a form needs something the standard lacks, put it in `standard_suggestions`.

## Page
- S1 One page frame for every input form: plain-words title (form number, if any, second and smaller), the person's name,
  a one-sentence purpose ("what this is for / who needs it"), then content. No private page styles.
- S2 Reading column with a maximum width (about 760-860 px of content at any laptop width); never full-width boxes.
- S3 The first answerable question is inside the first window (above 500 px from the top at 1440x900).
- S4 A sticky footer bar: Back / Save / Save and continue, same place on every form; long forms also show where you are
  (section list or progress) while scrolling.
## Relevance and gradual reveal
- S5 A form opens with at most ONE applicability question ("Did you ... in 2026?") unless the app already knows the answer
  (a statement on file, filing status, age, another form) - then it says what it knows and skips the question.
- S6 Reveal gradually: a section's questions appear only after its own gate is answered Yes; rare situations sit behind a
  single "Other / less common situations" disclosure at the end, never open by default.
- S7 Never show a section that cannot apply to this person (age, filing status, no business, no dependents, ended credit).
  Say nothing about it, or one line in "less common".
- S8 Never ask twice: a fact owned by another form is shown read-only with a link ("from Filing status - change").
- S9 Amounts that come from statements are shown as such (source named, editable only via an explicit "change").
## Sections and questions
- S10 Hierarchy has three levels only: section (card with a title) > sub-group (plain small heading, no nested card) >
  question. No card inside a card. No section holding a single yes/no in a box with a Clear button.
- S11 Order: common before rare; yes/no before amounts; the question that decides others comes first; follow the order of
  the paper the user holds when copying from a document.
- S12 Repeated items (employers, vehicles, children, properties): one row pattern everywhere - a titled item card
  ("Employer 1 - Acme"), Add at the bottom, Remove with confirmation, collapsed summary line when not being edited.
- S13 A running total / result line where the user would otherwise wonder ("Counted so far: $1,200").
## Fields
- S14 Label above the field, sentence case, a question or a plain noun phrase a non-expert understands without the form
  number; form/line reference, if useful, goes in muted text after it or in help.
- S15 Field width follows content: money 160 px, percent 96, date 160, ZIP 96, state 200, SSN 160, short text 320,
  long text full column. Money right-aligned with $; dates as MM/DD/YYYY; SSN masked with show/hide.
- S16 Visible boxes: 1 px border, white fill, 40 px high, one radius; text, select and date look like one kit.
- S17 Yes/No is one control everywhere (two-button segmented choice), never tiny radios, never pre-selected.
- S18 Required is marked one way; optional fields say "(optional)". Sensible defaults are pre-filled only when safe.
- S19 Spacing scale 4/8/16/24/32: label-to-field 6-8, field-to-next-question 20-24, section-to-section 32.
## Language
- S20 Plain words, second person ("you", "your spouse", "your child <name>"), grade 8 or below, one word per idea
  (glossary). No "taxpayer", "Family Head", "figure", "compute" in user text.
- S21 A note is at most two lines and only when it changes what the user enters; everything else goes to help.
  Help answers: what is this, where do I find it, what if I don't have it - in under 80 words, with an example.
- S22 Text contrast at least 4.5:1, notes included.
## Errors and saving
- S23 Format errors show at the field on leaving it; missing-required shows on Save as a list that jumps to the field.
  Saving partial work is always allowed. Messages say what to do.
- S24 Feedback after Save says what was saved and what is still needed; destructive actions confirm and can be undone.
## Speed
- S25 Keyboard: Tab order follows reading order; Enter does not submit by accident; Yes/No answerable by keyboard.
- S26 Count the cost: a typical user of this form should type only what is on their paper and nothing the app can work out.
## Upload screens, two-path choices and pre-filled values (added 2026-12-12 from the Last year's return screen)
- S27 Upload screens (added 2026-12-12 from the Last year's return screen): one drop zone inside the reading column, with a
  real "Choose a file" button and the file limits; one privacy line under it saying only what is true (what is read from the
  file, where the file is kept, that it can be deleted); after the file is read, ONE action that walks the user through what
  was read ("Check what we filled in") rather than a set of separate links; one message at a time, never stacked banners.
- S28 A choice between two paths (added 2026-12-12 from the Last year's return screen) is ONE question with two equal answers
  in the standard Yes/No control ("Do you have a copy of ...?" Yes, I'll upload it / No, I'll type my details) - never a large
  control for one path and a small "skip" link for the other. Neither answer is pre-selected; leaving the screen by Next with
  nothing chosen is recorded as the answer that needs nothing from the user, and the answer can be changed in every state.
- S29 Values pre-filled from an uploaded document or from last year's return (added 2026-12-12 from the Last year's return
  screen; extends S9 beyond statements) name their source at the field ("from your 2025 return") and in one note at the top of
  the screen, until the user confirms them by saving the screen or changes them. A value that may no longer be true this year
  (filing status, address) is offered as a question ("Last year you filed as ...; is that still right?"), never silently kept.
## Signpost pages, progress marks and conditional steps (added 2026-12-12 from the Amounts carried over screen)
- S30 Signpost pages (added 2026-12-12 from the Amounts carried over screen): a page whose rows only link to other screens is
  allowed in a guided sequence only when each row shows the state of what it links to (the amount saved there, or "Not
  entered"), the linked screen offers "Back to <this page>", and the page has one action that completes it ("None of these
  apply to me"). It never has its own input for a value another screen owns: one place to type each amount (S8).
- S31 Progress marks (added 2026-12-12 from the Amounts carried over screen): a tick, counter or "reviewed" mark shown to the
  user is worked out from what is saved (an amount on the owning screen, a recorded answer) - never held only while the page is
  open. A progress aid that resets is worse than none: remove it when it cannot be derived or saved.
- S32 Conditional steps (added 2026-12-12 from the Amounts carried over screen; extends S7): a step of a guided sequence may not
  list situations the app cannot yet know to be possible for this person. A step that matters only to some people comes after
  the questions that tell the app who they are, is listed only when a signal points to it (an uploaded document, an answer, a
  chosen statement, last year's return, a saved amount), shows the reason on each row, and puts the rest behind one closed
  "Other things ..." group. The step bar, the sidebar and Prev / Next are built from ONE list so they always agree, and when
  the step is not listed the last step carries one line that opens it.
## Names of statements, long pick lists, destructive confirmations, one statement one screen (added 2026-12-12 from the Your tax statements screen)
- S33 Names of tax statements (added 2026-12-12 from the Your tax statements screen): a statement is named in plain words first
  (what the paper is: "Wages from an employer"), then the form number printed on it ("Form W-2"), in brackets or as a muted
  second line; who sends it is the next line; the official IRS title stays reachable (hover text, help) and is never the first
  thing read. The name comes from ONE table (`us-tax-ui/src/app/data/statement-forms.ts`) and is used identically in the picker,
  the sidebar, Your checklist and messages. A plain name may not narrow what the form reports. The user-facing word is "tax
  statement" at first mention on a screen and "statement" after that - not "document"; the sidebar section is "Tax Statements".
- S34 Pick lists longer than about twelve items (added 2026-12-12 from the Your tax statements screen): what the app already
  knows the person needs comes first, each with its reason ("because: you ticked ..."), its state and a link; then the common
  items (about twelve); the rest behind ONE closed group, by life area, with a search box that finds an item by what is printed on
  the paper (the form number, typed any way). Items that cannot apply (a territory's wage form) are listed only when an answer, a
  tick or a saved entry points to them, and the search still finds them. An item is never listed twice.
- S35 Destructive confirmations (added 2026-12-12 from the Your tax statements screen; extends S24): a confirmation states
  exactly what will be lost (what, how many, and whose when it is another person's) and is skipped when nothing would be lost. A
  failed delete is said on the screen and leaves the thing as it was.
- S36 One statement, one screen (owner 2026-12-12; added from the Your tax statements screen): there is no screen that takes
  several files at once and no automatic recognition of what a file is. Each statement is typed or uploaded on its own statement
  screen. A screen that only chooses or lists statements gives each one a direct link to its own screen ("Enter or upload"),
  which shows "Back to <that screen>" (S30).

## The situation picker, long choice lists, where a result appears, which screens are listed (added 2026-12-12 from the What happened in 2026 screen)
- S37 The situation picker is the one source of "what applies" (added 2026-12-12 from the What happened in 2026 screen): the
  ticks on "What happened in {year}" are what S5 and S7 read on every other screen - they put tax statements on the list, they are
  why a screen is listed, and Your checklist is built from them. No other screen keeps a second list of what applies. Whose
  ticks: one shared list when the spouses file one return, one list per spouse when they file separate returns (both start
  from the shared list; back to one return the lists merge). A fact another screen owns (a spouse, a dependent) is said on the
  picker ("Already known: ..."), not asked again. What the app can work out (a statement already entered, last year's return)
  is offered as a suggestion with its reason and a "Tick it" button - never ticked for the user.
- S38 Long choice lists (added 2026-12-12 from the What happened in 2026 screen; the tick-list form of S34): one reading column,
  one line per item with the whole row clickable, the common items first (about twelve), the rest by topic behind closed rows that
  show how many are ticked inside, the rare items behind "Show less common" inside a topic, and a search that finds any item
  wherever it sits. No more than about twelve rows are visible before a disclosure. An item carries at most one short plain line
  (14 px, 4.5:1); the rule behind it - figures, form numbers - is help, closed until asked for. A figure in a row is this year's
  IRS figure, worded "about" when it depends on the person. An item that cannot apply to anyone this year is not offered.
- S39 Nothing is inserted above the control the user just used (added 2026-12-12 from the What happened in 2026 screen): a
  running result (a list of what was ticked, a total, a summary) sits below the controls or beside them, never above, so the
  row under the pointer does not move. What a click did is said next to the control that was clicked ("Added to Your tax
  statements: ..."), and so is a failure to save it - not at the top of a long page.
- S40 Which input screens the sidebar lists (owner 2026-12-12; added from the What happened in 2026 screen): the development
  build lists every input screen; the production build lists only the relevant ones. Relevant = switched on by a ticked
  situation, used by a tax statement the person has, needed by a household fact, or always needed (Get started, Personal,
  Refund and amount owed). Two things always hold: a screen that holds saved answers is listed, ticked or not; and "Show all
  screens" at the bottom of the sidebar lists the rest for the session. ONE function decides it for the sidebar, Prev / Next
  and Your checklist (`us-tax-ui/src/app/utils/screen-relevance.ts`); the switch is in `utils/debug-aids.ts`.
- S41 Undoing a choice undoes only what it added and what is empty (owner 2026-12-12; added from the What happened in 2026
  screen; extends S24 and S35): unticking a situation takes a tax statement off the list only when the tick added it, nothing
  is entered on it and nothing else ticked needs it. Anything holding data stays, and the screen says that it stays and why.
  Unticking never deletes the answers saved on a screen.

## Addresses, pre-answered questions, placeholders, rare boxes, one answer per return, single-question screens (added 2026-12-12 from the Personal screens)
- S42 The address pattern (added 2026-12-12 from the Personal screens): one section with plain sub-headings (where the mail goes,
  where the person lived, contact details). The common case - a U.S. address - is on the screen before anything is chosen, and
  typing in one of its boxes chooses it. Boxes in the order of the envelope (street, apartment, city, State, ZIP), widths by
  content, in one reading column. A ZIP code fills an empty State and says so; a State that does not fit the ZIP gets a hint and
  is never changed. A foreign address follows the form's order, and switching back keeps what was typed. A second person's
  address is one tick ("the same as yours") with a preview of the address meant, and that person's own contact details either way.
- S43 Pre-answered Yes / No (added 2026-12-12 from the Personal screens; extends S5, S18 and S20 of the checklist): the app may
  set an answer only when something on file makes it the likely one, and then (a) the reason is shown under the answer ("We
  answered Yes because ..."), (b) never over an answer the user gave, (c) it is saved only by Save - leaving by Next, Prev, a link
  or the sidebar does not save it and Your checklist still lists the question, (d) never where the app can see an exception (a
  U.S. territory address does not pre-answer "main home in the United States").
- S44 Placeholders show only the format (added 2026-12-12 from the Personal screens): an example of how to type the value
  ("e.g. 123 Main St", "(555) 555-0123"), never an instruction, a rule or a default. What the user must know sits in the label
  or a hint that stays visible while typing.
- S45 A box only a rare form needs (added 2026-12-12 from the Personal screens; extends S7): it shows only when that form is on
  the return - or when the box already holds a value - with one line saying which form needs it ("Needed for Form 4547 ...").
- S46 One answer per return (added 2026-12-12 from the Personal screens; extends S8): a question the return has one box for is
  asked once on a joint return, on the Family Head's tab, worded for both ("did you or your spouse"); a choice the form has a box
  for each spouse is asked for both on that one screen, each under the person's name. The spouse's copy is then only a pointer:
  it is not listed (sidebar, Prev / Next, Your checklist) unless it still holds old answers - then it says what it holds, that
  the joint return does not use them, and offers Clear all; cleared, it leaves the list at once. On separate returns each spouse
  has the full screen. The spouse's tab speaks about the spouse, to the Family Head: "About your spouse", "Your spouse's address".
- S47 Single-question screens (added 2026-12-12 from the Personal screens): the screen title is the only title - no inner
  section title repeating it; the question, one hint line, the answer, help behind the icon; what to do next is shown in place
  under the answer that needs it (links that come back), not on another screen.
- S48 Consequences are shown when the answer is chosen (added 2026-12-12 from the Personal screens; extends S21): what an answer
  allows, costs or needs next appears once it is chosen - what the named person may and may not do after Yes, a warning under a
  No that contradicts a statement on file - not as a paragraph before the question.
- S49 A control that changes a box's format states the format (added 2026-12-12 from the Personal screens): a tick or choice
  that changes what a box accepts ("This phone number is outside the U.S.") changes the line next to the box that says what to
  type and the example, at once; the message for a wrong value uses the screen's own name for the box.
- S50 The overview page (added 2026-12-13 from Your checklist): the return has ONE home page - the first item of the sidebar and
  the page the app opens on after sign-in once the set-up steps are done. Top to bottom: a band that says where the return stands
  (what is left / worked out on a date with the refund or amount owed / what must be fixed first) with the next action as one
  button ("Continue: <next item>", "Work out my return"); problems first, must-fix on top; then what is unfinished; finished items
  folded away behind "Show", each list keeping its own order. One list per return, grouped by person (You, Your spouse, each
  dependent) - never one list per person tab for the same return. A screen opened from it offers "Back to" it.
- S51 One status vocabulary on every list (added 2026-12-13, extends S20): To do (grey), In progress (amber), Done (green),
  Fix this (red) - one colour each; "Optional" (grey) for a question the form leaves to the filer; "Not added yet" (grey) for a
  tax statement. Two button words on a row: "Start" (nothing in it yet) and "Open". "To do" is never amber: amber is a warning
  colour. The icon for "to do" is not an empty circle (it reads as a radio button).
- S52 Optional questions never block "done" (added 2026-12-13): a question the IRS form leaves to the filer (unanswered = No) is
  shown as "Optional", is never counted as left, and never holds back "everything is filled in". A question every filer must
  answer (the digital asset question) is never treated as optional.
- S53 Messages from the engine (added 2026-12-13): each message is laid out as the message, then the screen to open as ONE
  button named by that screen's sidebar name (with the person's tab when it is another person's), must-fix before notes. There is
  one message per flag - no second "plain" copy. Target wording (the rewrite itself is outstanding N-7): one plain sentence that
  says what is wrong, what to do, an optional "Why?" with the full rule; no form line reference in the first sentence; the tax
  condition stays exact.
- S54 "I didn't get one" (added 2026-12-13): a list of expected tax statements lets the filer take an empty one off the list
  there, and the action says that the income is taxable with or without a form. It never removes a statement that holds entries.

## Facts before the choice, rare items, the people on the return (added 2026-12-13 from About you and Marital and filing status)
- S55 Facts first, then a suggested choice (added 2026-12-13): where the app can work a choice out from facts (the filing
  status), it asks the facts, SUGGESTS the answer with its reason in one sentence, and the user confirms it or picks another
  one. Nothing is chosen silently. Every option is listed; one the facts do not allow is greyed with "Not available:" and the
  reason, on white (no grey row). An option chosen earlier that the facts no longer allow stays chosen, with the reason in red.
- S56 Rare items in a closed group (added 2026-12-13, extends S6): items that almost nobody needs sit in one closed group at
  the end, named for what is in it, with a one-line summary beside the title. It opens by itself when it already holds an
  answer. A box that only some people have (a PIN, a date of death) sits behind its own Yes / No question; No saves it blank.
- S57 The people on the return, where they matter (added 2026-12-13): a screen whose answer depends on who is on the return
  lists them (you, your spouse, each dependent - "dependent", not "child") with Add / Change / Remove; opening another person
  saves this screen first and offers "Back to ..." on the other person's tab. Removing a person says what is removed, what
  stays, and what to check next - one text wherever the action is offered.
- S58 One answer, one place (added 2026-12-13, extends S47): a fact saved on another screen (the spouse's name and number, a
  date of death) is shown as a line with its source and "Change", not asked again; the box appears only while the other screen
  does not hold it.
- S59 Row-shaped choices and gaps (added 2026-12-13): 3 to 5 answers are visible rows (name in bold, one plain line under
  it), never a dropdown. Stacked questions keep a clear gap; a sentence that introduces boxes keeps a gap to the first box; a
  date, a number and a name box take the width of their content inside the reading column; the title, then the "* required"
  legend under it - no rule under the title, no card inside the card.
- S60 One Yes / No control (added 2026-12-13, owner 2026-12-12): every Yes / No question on an input screen uses the shared
  two-button control `app-yes-no` (`components/yes-no.component.ts`): two buttons side by side, the chosen one filled, neither
  chosen while unanswered - never a pre-chosen answer, never a dropdown, never a raw radio pair. The saved value does not
  change (the control maps to the screen's own true / false / 'Yes' / 'No'). It carries the one required mark and the red
  sentence itself when the screen asks. Not for statement forms and Tax Return forms (they mirror the IRS paper), nor for a
  two-answer choice that is not a Yes / No question (U.S. / foreign address, a person / a business).

## Per-item amounts, honoured gates, honest meters (added 2026-12-13 from the Adoption expenses screen)
- S61 Amounts of a repeated item belong to the item, not to its place in the list (added 2026-12-13 from Adoption expenses, N1):
  when an item is removed, every amount of the items after it moves with them - all of them, not one kind - and the freed last
  place is left blank. A blank card in the middle is kept rather than dropped, so nothing after it shifts. A remembered screen
  state about an item (an answer chosen but not yet saved, "picked from your dependents") is kept with the item, not its number.
- S62 A gate is honoured, or the screen says what still counts (added 2026-12-13 from Adoption expenses, N4): when the answer to
  a screen's opening question (or a section's Yes / No) hides entries that the calculation still reads, the entries are never
  deleted silently - the screen says in place "This screen still holds entries the return uses" with Clear all. A question the
  calculation never reads is not asked (a "claiming?" question that only hides boxes is dropped; S5).
- S63 A meter or an estimate compares like with like, or is replaced by the worked-out result (added 2026-12-13 from Adoption
  expenses, N6 / N7): a "limit used" bar may add only amounts that count against that one limit; a figure the screen works out
  itself must include every part the return uses (limits, timing, earlier years). When it cannot, the screen shows the figures
  of the last worked-out return instead, and "Work out your return to see it" while that is missing or out of date - no
  arithmetic in the browser (S13).
- S64 A pointer becomes a link (added 2026-12-19 from the dependent's own-return screens, V798): a 'this app has no screen' note is
  replaced by a link once the screen exists.
