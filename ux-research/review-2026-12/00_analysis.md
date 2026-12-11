# TaxBeans UI/UX analysis - combined (2026-12-10)

Analysis only. Nothing in the application was changed.

## How it was done
- 15 reviews, 471 findings, each in its own file under `findings/` (list at the end).
- Every screen was captured from the running app at laptop size: 724 screenshots plus measurements of gaps, box sizes,
  alignment, fonts and colours (`screens/`, `data/metrics/`).
- Every visible text (about 20,000) and every field name (about 96,000 across five layers) was swept by script.
- Limits: the test account held one W-2, so return forms were blank in the screenshots. Upload, PDF output, a compute with real
  warnings and the card-payment form were not seen live. Competitor screen detail is mostly from prior knowledge, because most
  competitor sites refused automated reading. Rewrites of labels and warnings are wording proposals, not checked for tax accuracy.

## The picture in one paragraph
The engine is far ahead of the interface. A user who finishes their inputs gets no answer: Compute return ends silently, there
is no summary, no review step, and no way to file - not even a complete package to print and mail. Before that point the user
faces about 250 sidebar items in alphabetical order, named mostly by form number, with no sign of what applies to them, what
is left, or what is wrong until they compute. The screens themselves come in several generations that look different, and
their words are written for someone who already knows the forms.

## A. What is missing (highest impact)
1. **A result.** After Compute return nothing changes on screen. The refund / amount owed appears only as lines on Form 1040
   and as one sentence on the ninth screen under "Applications". (SH-25, SR-31, VS-15)
2. **A way to finish.** No review step, no plain summary, no combined download, no filing instructions. For a mailed return:
   no signing guidance, attachment list, payment voucher, mailing address or record of what was sent. (filing A, B)
3. **Online filing.** Laid out in 13 steps in `filing_flow_and_missing.md`. Not collected today: the signing data (self-chosen
   PIN, last year's income figure, per spouse), consents, a frozen copy of the filed return, and saved check results. The
   reviewer judges the January 2027 season out of reach; 2028 is the earliest sound target (inference).
4. **Issues shown where they happen.** Problems surface only on compute, as a numbered text block with no links. A "Fix"
   button lands at the top of a screen, never on a field - flags carry no field id. One click overrides every skippable stop
   at once with no reason recorded. (IS-1 to IS-8)
5. **Relevance.** The sidebar is not tailored: about 205-250 items for a filer who needs about 12. The "Select tax scenarios"
   screen already maps 100+ situations to screens but does not shorten the list. (SH-13)
6. **Progress.** No tick, badge or "what is left" outside one checklist screen. Prev/Next covers 11 screens of about 106.
7. **State returns.** None, and no message about it.
8. **Trust basics.** Privacy and Terms links go nowhere behind a required "I agree" tick; the bell shows a fixed "10" with ten
   invented messages; no price is shown; the paywall opens on first compute before any result; "Pay by card" is a demo that
   accepts a real card number (from code, not seen live); a build-date footer shows on every screen.

## B. Tax Return section (the owner's requirements)
- **Only relevant forms:** 113 rows show for every return. 106 sidebar conditions are switched off for debugging. There is no
  single "this form is in the return" signal, and the old conditions would be wrong on a separate spouse's or dependent's
  return. Recommended: one list per return from the backend. (SR-16, SR-17)
- **Order:** alphabetical today - Form 1040 is fourth, schedules start near row 86. Recommended: on screen Form 1040, then
  schedules, then forms by number; in the downloaded file the IRS attachment sequence. The sequence numbers are not stored
  anywhere yet; a first table is in the findings (a few doubtful, five missing). (SR-18)
- **"Show all fields":** on all 113 forms in three looks, one shared definition plus 43 pasted copies; no production switch
  exists. One form's text tells users to press it "to inspect the template field names". (SR-19, VW-17)
- **Print / download:** there is no Print button; forms have "Save as PDF" (fills the IRS template, opens a new tab).
  Download-all is feasible. Every competitor offers one combined PDF; none found offers a zip. Suggested: combined PDF as the
  main action, zip of separate forms beside it. (SR-20, competitors)
- **Around the forms:** nine different page-head layouts, toolbar at 12 heights; Form 1040 matches none and has no title.
  Empty forms use 10 different headings or none, and still show a blank form with "Save as PDF". (VW-15, VW-16, VW-21)

## C. Input screens
**Length and relevance**
- 52 of 85 input screens exceed two windows with gates open; 11 exceed five. Business income is nearly eleven windows.
- On 11 income screens the first Yes opens rare sections for everyone. "Standard or itemized deductions" has about 180
  possible questions with no skip when the standard deduction clearly wins.
- 17 business / industrial credit screens are offered to everyone. Ended credits (Clean vehicle, Alternative fuel) still open
  full entry screens.
- Facts are asked twice: ten in Incomes, five groups in Deductions; being married is entered in five places.
- A single W-2 filer needs 16 answers but sees about 26 questions on 11 screens, each with its own Save.

**Hierarchy and flow**
- Every sidebar section is alphabetical: Employment is 11th in Incomes; "Standard or itemized deductions" is 32nd of 33;
  Personal starts Address, Digital assets, Filing status. 13 items under Incomes are not income.
- Filing status is a list of six IRS terms; the helping questions come after the choice and only raise conflicts.
- The Dependent screen has about 56 possible questions in the IRS's test order, with the verdict at the bottom.
- 26 deduction screens open as a titled box with a Clear button around a single Yes/No.
- On long screens only the top bar stays while scrolling; Save is at the very end.

**Look: gaps, boxes, alignment (measured)**
- Text and money boxes have no border and a fill almost identical to the page (about 1.05:1), so empty boxes are barely
  visible. Dropdowns are bordered and differ in height (39 vs 41 px), corner radius (6 vs 8) and text size (16 vs 14.4).
- Notes and instructions are light grey at about 2.56:1; green links about 2.54:1; Employment's Yes/No text 1.23:1. The
  accessibility minimum is 4.5:1. Labels are darker than the notes that explain them, and the question label is the smallest
  text on the screen.
- Sections sit 48 px apart (24 on some spouse screens), while on some screens a label sits 3 px under the box above it.
  The first question starts more than a third of the way down the window.
- 18 distinct box widths in Deductions; every box in a row gets the same width whatever it holds (ZIP and State 621 px wide).
  At 1920 wide nothing has a maximum width (one text box is 1,473 px).
- A label that wraps pushes its box 17 px below its neighbours (17 screens). Repeated rows start at four different left edges.
- Plain browser buttons on four screens, plain browser checkboxes on two, radio buttons in three sizes.

**Consistency**
- Two generations of input screens: about 25-30 share one layout; 10-16 hand-built ones (Employment, Tips, Interest, IRA,
  Pension, Adoption, Child care...) each differ. The 12 Personal screens come in four looks and match neither.
- Child and dependent care has no form styling at all; Employment's "Chapter 11 bankruptcy" section sits outside the styled
  area. Section title and Clear are invisible on Identification and Address.
- No design tokens: 204 distinct colours (79 greys, 47 blues), 215 of 317 components with private styles, at least 8 button
  families, 5 dialog looks, 3 screen-title styles, 4 bottom-bar layouts, 5 repeated-row patterns, 7 note looks.
- Recommended standard: the shared list-driven layout, after fixing its own defects (written out with exact values in
  `visual_incomes.md` and `visual_deductions.md`).

## D. Language
- 6,638 form references in the interface; 1,351 in labels, titles and buttons; 488 labels mean nothing without the form or
  line number. Only about half of first mentions give the form's title.
- All 115 Tax Return sidebar names are bare numbers; 38 of the other 95 names are unclear to a non-expert.
- Input screens hold about 234,000 words, 140,000 of them behind 1,349 help icons. 46% of texts read at ninth grade or above.
- About 1,130 distinct warnings, median about 281 characters; 84% name a form, 58% a line or box; 36 blocking ones give no
  next step.
- One idea, many words: you / Family Head / taxpayer; compute / figure / calculate / work out; Clear / Remove / Delete /
  Reset; 91 variants of "Add"; required marked five ways, or not at all on 64 of 118 screens. Dates are typed year-first.
- A dependent's Employment screen addresses the dependent as "you"; other dependent screens use "you" for the parent.

## E. Field names
- 96,425 names inventoried. Outside the PDF maps about 60% are clean; personal input screens are healthiest (about 80%).
- Weakest: statement screen keys (43 screens bind `box1`-style keys though the backend has a semantic name), output JSON keys
  (39 still carry a different line number from the column renamed in V742), and the served "semantic" PDF maps (28% raw paths).
- 1,051 labels on 11 forms are raw PDF paths ("Page1 0 F1 01 0"). Reviewers disagree on whether Forms 8853 / 8889 are
  reachable by a user today - not resolved.
- Names reach users: hover text on return-form boxes is the field name; one error message prints the raw key.
- 396 names contain a year; 53 YAML names contradict their own label (`prior2024Agi` holds 2025 AGI). Two intake YAML files
  do not parse (`3ab-dividend-income-taxpayer.yaml`, `-spouse.yaml`).
- A 13-rule naming convention, 70 proposed renames and a rename order are in `field_names.md`.

## F. Statements
- The picker lists 51 form numbers over 2.5 windows with no search, no plain descriptions and no "common" set; mortgage and
  tuition forms sit under "Other".
- Copies are labelled "#1, #2" across the household with no payer or owner name. Upload overwrites the open copy; nothing
  marks which boxes were read or how sure the reading was. HEIC photos are not accepted.
- From code, not confirmed live: a statement type saved by one person disappears from the other person's picker, where the
  only action deletes it for the household.
- The entry bar wraps into one, two or three rows depending on the form name; at 1366 wide even Form W-2 wraps.

## G. Competitors (see caveat above)
- Every successful product tailors the list with a short "about your year" picker and shows a running result.
- Price presentation drives satisfaction; an honest single price shown up front is an open position.
- Nearest rival for a forms-first product is FreeTaxUSA; real IRS forms visible at any time is where TaxBeans is different.
- IRS Direct File was suspended in October 2025; no restart was found.
- Laptop-only is defensible if said up front.

## H. Likely defects found on the way (not design)
1. Dependent tab: Uncollected Social Security and Medicaid waiver count every W-2 in the household (checked in code); Tips
   shows the same mismatch. Effect on figures not traced.
2. Spouse's Premium tax credit screen has no Reset / Save bar.
3. Six screens remove a row with no confirmation; a failed dependent delete shows nothing.
4. An Angular error on every page load (tab label flips); the profile request returns "not found" on every load.
5. Spouse Social Security: statement counts run together as plain text. Pension: a radio row prints over a label.
6. Inside return forms (blank capture, needs real data): caution icon over "Part I" on Schedule 3-A, stray checkboxes on
   Schedule 1, text past the page edge on Form 8949, Form 8839 drawing no boxes; a draft watermark on Schedule 3-A.
7. 11 codes in the non-overrideable list are raised nowhere.
8. The e-file plan says IRS testing opens 13 December 2026; the filing reviewer read 13 October 2026. Not yet checked.

## I. Direction recommended
1. **Home and result first:** make the checklist the home screen with a result card (refund / amount owed in plain words),
   then a Review page, then a "Finish" step that produces the combined PDF and mailing instructions.
2. **Tailor and tick the list:** let the scenario picker shorten the sidebar; show a status per screen; put sections in the
   order people think (person first, then papers, then the rest); extend Prev/Next over the user's own list.
3. **One design system:** tokens for colour, type, spacing, boxes and buttons; one input-screen template; one wrapper for
   statements and one for return forms. Fix box visibility and contrast everywhere at once.
4. **Issues model:** four levels (Must fix / Fix or confirm / Check / Good to know), per-item accept with a record, growing
   into checks on save, sidebar marks and landing on the field.
5. **Plain-language pass:** a glossary and one vocabulary; plain names with the form number second; rewrite warnings as
   what happened / what to do / why.
6. **Tax Return for production:** backend list of forms in the return, the agreed order, hide "Show all fields", combined PDF.
7. **Field names:** adopt the convention, start with the names users can see and the keys left behind by V742.

## Decisions for the owner
44 are written out with examples in the findings (12 in issues, 14 in filing, 10 in statements, 8 in field names). The ones
that shape everything else:
1. Navigation: checklist home + tailored list (recommended), or a fully guided step-by-step flow?
2. Launch path: print-and-mail first, with online filing later?
3. State returns: launch federal-only and say so?
4. Download: combined PDF as the main action, zip beside it?
5. Overrides: one at a time with a reason, instead of all at once?
6. Field renames: approve the convention and the order?

## Files
`findings/`: shell_journey, visual_shell, personal, visual_personal, incomes, visual_incomes, deductions, visual_deductions,
statements_and_return, visual_wrappers, language, field_names, issues_and_overrides, filing_flow_and_missing, competitors,
capture_notes. Data in `data/`, screenshots in `screens/` (three account-dialog screenshots show a real email and phone -
do not share them as they are).
