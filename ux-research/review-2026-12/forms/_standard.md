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
