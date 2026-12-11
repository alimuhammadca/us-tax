# Batch `start_personal` - notes (Get started + Personal, family-head tab)

Analysis only. 11 form files written under `forms/json/` (prefix `taxpayer__`): `prior-year-1040`, `prior-year-carryovers`,
`tax-scenarios-select`, `statements-select`, `your-checklist`, `filing-status`, `address-taxpayer`, `digital-assets-taxpayer`,
`identification-taxpayer`, `presidential-election-campaign-taxpayer`, `third-party-designee-taxpayer`.
The three extra captured states (`your-checklist.with-4-scenarios`, `tax-scenarios-select.with-4-ticked`,
`your-checklist.after-compute`) were used as evidence inside `your-checklist` and `tax-scenarios-select`.
Adding a spouse and a dependent (person tabs, which no form owns) is covered in `taxpayer__filing-status.json`
(four findings starting "PERSON TABS", proposed steps 2 and 4, `possible_defects`), with cross-references in
`tax-scenarios-select` and `your-checklist`. Tiles are in `tiles/forms/start_personal/`.

## Scores (1-5, average of seven)

| Form | Avg | Lowest areas |
|---|---|---|
| statements-select | 2.14 | language 1, sections/flow/speed/relevance 2 |
| prior-year-carryovers | 2.14 | relevance 1, language/flow/speed/consistency 2 |
| tax-scenarios-select | 2.29 | layout, flow, speed, relevance, consistency 2 |
| filing-status | 2.29 | layout, language, sections, flow, consistency 2 |
| digital-assets-taxpayer | 2.29 | layout, sections, flow, speed, consistency 2 |
| presidential-election-campaign-taxpayer | 2.29 | all 2 except language 4 |
| your-checklist | 2.57 | language, flow, relevance 2 |
| identification-taxpayer | 2.57 | sections, relevance, consistency 2 |
| address-taxpayer | 2.57 | sections, flow, consistency 2 |
| third-party-designee-taxpayer | 2.71 | language, consistency 2 |
| prior-year-1040 | 3.43 | consistency 2 |

## Cross-form patterns

1. **The start-up steps do not control anything.** `tax-scenarios-select` is meant to say what applies, yet its 106 ticks
   only add statements and a summary box; the sidebar keeps all ~80 Incomes / Deductions / Applications links and every
   form re-asks its own first Yes/No. This is the single biggest lever for S5/S7 in the whole app: one set of answers
   should drive the sidebar, the checklist and each form's first gate.
2. **The order of the five steps is wrong for a non-expert.** Step 2 (`prior-year-carryovers`) puts 15 preparer-level rows
   ("Suspended at-risk business loss", "§163(j)") in front of every user before the app knows anything about them; step 4
   (`statements-select`) asks in form numbers what step 3 just asked in plain words; step 5 (`your-checklist`) is the only
   progress view and is then left behind. Proposed order: last year's return -> who is on the return (marital status,
   spouse, children) -> what happened in 2026 (with the documents as its result) -> overview. Carryovers become one
   conditional question later.
3. **Nobody owns "who is on this return".** Spouse and dependents are created only through two small toolbar buttons
   ("Add spouse", "Add dependent"). Choosing "Married filing jointly", ticking "I'm married" or "I have children under 17"
   creates no one and points nowhere. Removal is a red "Delete selected" beside the Add buttons with the dialog
   "Remove? Remove the spouse? This clears the spouse profile data." A household step is needed (see filing-status JSON).
4. **Facts are asked two to four times across this batch.** Married (scenarios card, filing status, Add spouse, upload);
   children (scenarios, Add dependent); combat zone (Identification, scenarios, Combat pay); crypto (scenarios, Digital
   assets, Form 1099-DA); spouse name and SSN (spouse Identification, filing status MFS boxes); spouse date of death
   (two screens, with a conflict message between them); documents (scenarios, Select statements, checklist).
   The one good example of reuse is the spouse address ("Same as ... address" with a preview) and the community-property
   answer pre-filled from the address with its source shown - copy that pattern.
5. **Decision before facts.** Filing status asks for the legal category first and the facts second, then reports conflicts
   as errors. Address opens with "Is this a foreign address?" for a 99% U.S. audience. Both should start from the common
   case / the facts.
6. **Optional IRS boxes are enforced as required.** Presidential campaign fund and third party designee carry a required
   marker or count toward checklist completion; with the rule that every selected statement must have an entry, the
   checklist's "Everything on your checklist is done" is unreachable for many correct returns.
7. **Three one-question pages.** Digital assets, Presidential election campaign and Third party designee are each a full
   page (two of them a titled card with a Clear link around one Yes/No). Merge into one "Final questions" page.
8. **Six Personal screens, four page frames.** Title 21.6 px with 0 margin (Identification, Address), 21.6 px with rule
   (Filing status, Third party designee), 18.7 px (Digital assets, Presidential election campaign); section header shown
   on three, hidden by `display:none` on two, absent on one; help icons green on five, grey on one; max width none / 920
   px; action bar Prev-Save-Next on five, Prev-Save on one; Get started pages have Prev-Next or only Next. Every component
   carries its own copy of the card styles.
9. **Controls.** Yes/No is a 13 px native radio everywhere (S17); text boxes are borderless grey fills while selects are
   white with a border (S16); widths follow the grid, not the content - ZIP 318 px, middle initial 191 px, IP PIN 487 px,
   occupation and county 993 px (1,473 px at 1920) (S2, S15); date of birth is masked and typed year-first.
10. **Alphabetical sidebar order** makes Address the first Personal screen (before the user's name) and puts the three
    one-question pages between the important ones; the checklist lists the same six screens in a different order.
11. **Language.** Best: the first-person scenario labels and the prior-year upload page. Worst: statement cards (form number
    + IRS title, printed twice in the checklist), carryover rows, filing-status follow-ups copied from the paper form
    ("If you checked the HOH or QSS box..."), the MFS panel ("MFS", "AGI", "figures"), compute messages on the checklist,
    and "Family Head" as the tab name and in the text of several screens and their spouse copies (carryovers, checklist, address, filing status, designee).
12. **Notes too small and too pale.** 12-13.6 px text in #7B8087 (about 4.0:1) carries most of the explanatory content on
    the scenarios, statements and carryover pages (S22).

## Merge / split / move

- **Merge** Identification + Address -> one "About you" page per person (same layout for you, spouse, dependents).
- **Merge** Digital assets + Presidential election campaign + Third party designee -> "Final questions" (end of Personal,
  or the final review/filing step).
- **Merge** Select statements into the result of "What happened in 2026?" and into the checklist's documents group; keep a
  manual "Add another document" list (with search and upload-and-sort) under Statements.
- **Move** Prior-year carryovers out of the opening steps: conditional question later, pre-filled from last year's return.
- **Move** Your checklist out of Get started to the top of navigation as the home/overview of the return, household-wide.
- **Rename / restructure** Filing status -> "Marital and filing status": facts first, suggested status, creates the spouse,
  hosts the "together vs separately" comparison; community property / domestic-partner amounts become their own
  conditional screen.
- **New** household step "Who is on your return?" (owner of add/remove spouse and dependents).
- **Hide** the spouse's Filing status and Third party designee pages on a joint return (empty stops today).

## Suggestions for the standard

- Rule: when a decision follows from facts, ask the facts and show the decision as a result with its reason.
- Rule: a situation picker's answers are the single source for S5/S7 on every other form.
- Rule: no page for a single Yes/No; no signpost-only page inside a guided sequence.
- Rule: optional boxes on the IRS form are never required in the app and never block "done".
- Rule: one household list is the only place to add or remove a person; removal lists what is deleted.
- Rule for long pickers (more than about 12 items): one column, one line each, common first, rest behind a disclosure
  with search; content is never inserted above the control just used.
- Rule for the overview page: status band, problems first, one Continue button, finished items collapsed.
- Status vocabulary: To do / In progress / Done / Fix this - same words and colours on every list.
- Document naming: plain description first, sender, form number muted - identical in picker, sidebar, checklist, messages.
- Clarify S17 vs S5: a Yes/No may be pre-answered from another answer when the source is shown; never pre-answer "No" to a
  question the IRS requires (digital assets).
- S15 additions: which values are masked (SSN, PINs) and which are not (dates); an address pattern (ZIP fills city/state).
- S4 addition: the last screen of a section still has "Save and continue"; no panels after the action bar.
- Extend S9 to values pre-filled from an uploaded prior-year return (source tag until confirmed).
- Glossary entries needed: statement -> tax document; scenario -> what happened / situation; carryover; designee; the
  three different PINs; "Family Head" -> you / first name.

## Possible defects worth a look (details in each JSON)

- prior-year-1040: skipped message says "Next, select your tax scenarios" but the button goes to Prior-year carryovers.
- prior-year-carryovers: step pill can never tick; "reviewed" marks reset on leaving the page; link labels differ from
  the sidebar labels.
- tax-scenarios-select: card tooltip shows book chapter references (`title` = `bookRef`); "I'm married" / children ticks
  drop their spouse/dependent links silently.
- statements-select: untick always asks to delete entries even when none exist; failed delete is silent; Form 1098-Q
  offered though out of scope.
- your-checklist: "all done" unreachable with optional items / unreceived statements; nothing changes after compute.
- filing-status: MFS panel shown to users with no spouse; removing a spouse clears only four profile fields (other spouse
  data appears to stay); failed dependent delete is silent; empty Spouse tab remembered only in the browser.
- identification / address: section header and Clear hidden with `display:none`; unnamed radio groups.
- third-party-designee: no Next button; format error blocks save (other Personal forms save partial data).

## Not checked

- No live browser use (per the brief). Everything behind a choice the capture did not make is "from code, not seen":
  all filing-status branches (the expanded capture equals the default), the foreign-address boxes, the uploaded /
  reading / error states of Last year 1040, a "Must fix" message and the "all done" banner on the checklist.
- Spouse copies were read in code; of their screenshots only filing-status-spouse and the Identification shot in
  `screens/shell/person-tabs.spouse-added.png` were opened.
- The dependent form itself (dependent batch); only the first tile of the new-dependent capture was viewed for the
  person-tab analysis.
- The 106 scenario descriptions were not each checked for tax accuracy; YAML intake specs were not compared line by line.
- Word counts are estimates from measured character counts; `first_question_y_px` uses the metrics' coordinates
  (content area, below the 57 px top bar).
- Any threshold figures proposed for labels (Earned Income Credit ceiling, child's investment income) are placeholders to
  verify against 2026 IRS sources.
