# Batch deductions_1 - notes (8 Deductions forms, family-head tab)

Forms: Standard or itemized deductions; Additional deductions (Schedule 1-A); Small employer health insurance credit
(Form 8941); Fuel tax credit (Form 4136); Premium tax credit (Form 8962); Qualified business income deduction; Empowerment
zone employment credit (Form 8844); Home energy credits (Form 5695). One JSON each in `forms/json/taxpayer__<form_id>.json`.
Analysis only - nothing under us-tax-ui / us-tax-be / yamls was changed, nothing was run.

Method: read each component template and its field lists / getters, the help-text files where they exist, the per-form
metrics (`data/metrics`), and LOOKED at every default and expanded capture (tall ones sliced to 1440x1300 tiles under
`tiles/forms/deductions_1/`) and all eight spouse captures. Built on `findings/deductions.md` (DE-n) and
`findings/visual_deductions.md` (VD-n) without repeating them finding for finding.

## Scores (1 poor - 5 good, against forms/_standard.md)

| Form | layout | language | sections | flow | speed | relevance | consistency | sum |
|---|---|---|---|---|---|---|---|---|
| Small employer health insurance credit | 2 | 2 | 2 | 2 | 3 | 1 | 2 | 14 |
| Empowerment zone employment credit | 3 | 2 | 3 | 1 | 3 | 1 | 2 | 15 |
| Standard or itemized deductions | 2 | 3 | 2 | 2 | 2 | 2 | 3 | 16 |
| Fuel tax credit | 2 | 2 | 2 | 3 | 2 | 3 | 2 | 16 |
| Qualified business income deduction | 2 | 2 | 3 | 2 | 3 | 2 | 3 | 17 |
| Additional deductions | 2 | 2 | 3 | 3 | 3 | 3 | 3 | 19 |
| Premium tax credit | 3 | 2 | 3 | 3 | 3 | 3 | 3 | 20 |
| Home energy credits | 4 | 3 | 3 | 2 | 3 | 2 | 3 | 20 |

Standard or itemized deductions matters most by far: it is the only one of the eight that every filer must pass, it is the
largest input form in the app (2,036 px closed, 6,675 px with every gate Yes, 106 inputs captured, about 180 possible), and
its score is low on exactly the things most filers feel (relevance, speed, flow).

## Cross-form patterns

1. **The app knows the answer and asks anyway (all 8).** Standard: Form 1098 interest / points / box 10 property tax and
   W-2 state tax are on file, yet seven "Did you pay ...?" gates and typed boxes. Additional deductions: W-2 box 12 code TT
   overtime is on file but typed (and the typed figure is then ignored). Premium: Form 1095-A on file does not answer the
   gate; family size and state table are worked out but shown as grey placeholders. QBI: sources are known to be empty and
   the page still shows three boxes. Energy and QBI: last year's carryover is imported silently into a blank box. 8941 /
   8844 / Fuel: the business name, EIN and activity code are on Business income / Farm income.
2. **No result anywhere.** None of the eight shows what the deduction or credit comes to from the calculation. Two show
   local running lines (Fuel "Fuel tax credit: $0.00 - Form 4136 line 17", Form 8941 "Line 1: 1 employees; line 2: ...",
   Form 8844 "Counted: $0") as unstyled black text in form-line language; Form 8844's disagrees with the calculation for 2026.
   Code comments on three forms say an earlier estimate / preview was removed because it disagreed with the calculation -
   the fix is to show the calculation's own numbers, not a second formula.
3. **Ended or dead content still asks questions.** Form 8844 (zones ended 12/31/2025) takes wages that earn nothing; Home
   energy keeps the old menu name and shows the "ended" message only after a Yes; Premium keeps a question labelled
   "(Since 2026 this no longer changes the credit.)"; Fuel's home path renders five empty fuel boxes and a diesel question.
4. **Business-only screens shown to everyone.** Forms 8941 and 8844 (and the business half of Fuel, and QBI) are listed for
   wage earners and for every spouse; each of these components already loads the list of the person's businesses.
5. **"Saved. Still to answer: ..." for untouched optional gates** - "whether there is a credit" (8941, 8844), "whether there
   is a fuel tax credit", "whether there was Marketplace coverage", "the first question" (energy). A banner sentence, no
   links, raised on screens almost nobody needs.
6. **Section = a box with one yes/no and a Clear pill** (26 screens per VD-10; here: 7 boxes on Standard, 3 on Additional,
   the first box of the other six), often titled "The credit" (8941, 8844, Fuel - Fuel has two sections with that title) or
   repeating the page title (Energy).
7. **Form-part titles and line references in labels**: "(lines 1-4)" ... "(line 17)", "Lines A-C", "Employees (Worksheets
   1-4)", "(Part IV)", "(Part V)", "(line 1)", "(line 4)", "(line 2b)", "The business (Part I)", "Gasoline (line 1)",
   "Qualified zone wages (line 1)", "Cooperative patron (Form 8995-A Schedule D)".
8. **Spouse copies decide "joint" three ways.** In the same captured household (not a joint return): Premium's spouse copy
   says "On a joint return ... nothing is entered here" (rule: not separate); Fuel's shows the full form (rule: joint only);
   Additional deductions' shows only the car loan part but keeps the full subtitle. Wording of "the other person" also
   differs: "the Family Head's screen" (Standard, Premium) vs "E2E's screen" (Energy) vs a link with the name (Fuel).
9. **Visual breaks shared by the batch**: full-width content (993 px at 1440; 1,473 px at 1920 on Standard), 298-304 px
   borderless money boxes with a grey "0.00" (VD-12), help icon at the far right of yes/no rows (VD-15), section gap 48 px
   on seven forms and 24 px on Standard (VD-8), static Reset / pale Save bar at the very bottom, dates as YYYY-MM-DD, two
   clipped dropdowns ("Auto - the larger of standard o...", "The 48 states and DC (from t..."), raw browser "Add an
   employee" button and grey un-confirmed "Remove" on the two config-driven credit screens.
10. **First question below the first-window line (S3: 500 px)**: Additional deductions y 642 (two note-only boxes first),
    QBI y 580 (nine lines of grey prose first). The other six are at 340-390.
11. **Accessibility (from code, all 8)**: help icons are focusable `<i role=button>` with click only; yes/no labels point
    at a div and radiogroups have no accessible name; Enter in any box submits.

## Merge / split / move / rename

- **Standard or itemized deductions**: keep as one form with gradual reveal; list FIRST in Deductions (today 32nd of 33);
  merge the 2-question spouse copy into it; rename "Standard deduction or itemizing".
- **Additional deductions (Schedule 1-A)**: rename "Tips, overtime and car loan interest"; list second; delete the two
  note-only boxes; Incomes item "Tips" (Form 4137) needs a different name to avoid two "Tips".
- **Forms 8941 and 8844** (with 6765, 8826, 8881, 3800 from other batches): one "Business credits" group shown only when a
  business or farm exists, reached from the business screens. **Form 8844: remove or reduce to a notice for 2026.**
- **Home energy credits**: for 2026 move the single carryover amount to Prior-year carryovers; keep at most a notice;
  rename "Solar credit left over from 2025".
- **Premium tax credit**: rename "Health insurance from the Marketplace"; open it from the Form 1095-A statement; hide the
  spouse item on a joint return.
- **QBI**: rename "Business income deduction (20%)"; list only when a source exists; K-1 Statement A figures belong with the
  K-1 statement; carryforwards belong on Prior-year carryovers.
- **Fuel tax credit**: stays, under "Less common credits", renamed to say who it is for.

## Suggestions for the standard (forms/_standard.md)

1. **Result band**: where the app can state the outcome (which deduction, credit amount, repayment) the form shows it at
   the top from the last calculation, labelled with its time - never from a second formula in the page.
2. **Topic check-list gate**: a form with more than three parallel optional parts asks one multi-select question instead
   of one yes/no box per part (S5 allows one applicability question but does not cover many parts).
3. **Ended / suspended credits**: menu label and first line say "ended in <year>"; nothing is collected that cannot count;
   carryovers are routed to one named screen.
4. **Parent facts**: a form that needs a business, rental, dependent or statement is not listed until that fact exists.
5. **Empty state**: when the app knows a form does not apply, the body is one sentence plus "I have something to add".
6. **Worked-out values** are read-only facts with "change" - never inputs with the value as a placeholder; an imported
   prior-year value is always shown with its source (a blank box must not secretly mean "use the import").
7. **Follow-ups depend on the effective amount** (statement + typed), not only on a typed box.
8. **Thresholds**: when an amount counts only above a floor or below a cap the app can compute (7.5% of income, $40,400,
   QBI threshold), the question or a running line states the person's own figure; questions that matter only on one side
   of a threshold are hidden on the other side, with a margin.
9. **No box the calculation ignores; no question that cannot change the return** (even with a disclaimer).
10. **A section with no visible fields is never rendered**; a section card never holds only notes.
11. **One shared rule for spouse copies** (own form vs pointer vs hidden) and one way to name the other person (the name).
12. **"Still needed" list** never includes an untouched optional gate; items are links.
13. Field kit additions: a month picker; a "pick from the statements / businesses on file" control; "who paid" placed
    under the amount on separate returns.
14. S12: the first repeated item is a card too; no yes/no controls inside a multi-column field grid.

## Possible defects worth a look before any redesign

- Standard: home-loan follow-ups ("more than $750,000?", "all used for the home?", "how were the points paid?") appear
  only when an amount is TYPED; a user relying on the Form 1098 on file never sees them (`sd-interest.component.ts:49-56`).
  A typed interest figure replaces all Forms 1098, not adds to them (`Form1098RentalLink.java:147-150`).
- Standard: "Money stolen in an investment fraud or Ponzi scheme" box is open to every filer (outside its gate).
- Additional deductions: typed W-2 overtime is ignored when a statement has code TT - no sign on screen.
- Form 8844: page shows wages "Counted" while the 2026 calculation uses none.
- Fuel: home-kerosene path renders five empty sections and an irrelevant diesel-dye question.
- Premium: the "no longer changes the credit" question; spouse copy says "On a joint return" for a non-joint household.
- Energy: the "ended" warning is shown only after a Yes to the carryover question.
- 8941 / 8844: unstyled "Add an employee" button; row Remove without confirmation; "1 employees".

## Not checked

- Nothing was run live (no browser, no build): reveal rules, Save messages, keyboard behaviour are from code.
- Captures do not cover: Standard's K-1 (Form 1041), territory and "Who paid" sections, the sales-tax path and every reveal
  that needs a typed amount; Additional deductions' Forms 1099 tip lists and the dependent copy; Fuel's business path (35
  lines, activity buttons); Premium with statements, dependents, QSEHRA, marriage; QBI with businesses / K-1 cards; the
  pre-2026 body of Home energy; any separate-return or joint-return spouse variant (the captured household is neither).
- Help texts were read in full only for Standard (about half the keys) and in part for the others; the intake YAMLs were
  sampled for Standard only.
- Contrast numbers are quoted from `findings/visual_deductions.md`, not re-measured; 1366 / 1920 behaviour was checked from
  metrics for Standard only.
- Tax figures in proposed wording (limits, thresholds, rates, line numbers) are examples to be bound to reference data /
  IRS text - see `tax_wording_cautions` in each JSON.
