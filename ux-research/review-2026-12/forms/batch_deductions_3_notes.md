# Batch deductions_3 - notes (9 Deductions forms, family-head tab)

Analysis only. One JSON per form in `forms/json/taxpayer__<form_id>.json`. Screenshots were sliced into 1440x1300 tiles under
`tiles/forms/deductions_3/` and looked at; components were read in `us-tax-ui/src/app/forms/`.

| Form | Score sum (of 35) | Lowest scores | Possible questions | Height default / all open |
|---|---|---|---|---|
| Suspended passive losses (Form 8582) | 12 | language 1, relevance 1 | 16 | 1,340 / 1,996 |
| Credit for increasing research activities (Form 6765) | 13 | language 1 | 21 | 856 / 2,529 |
| General business credit (Form 3800) | 15 | consistency 1 | 5 per row | 856 / 888 |
| Foreign tax credit (Form 1116) | 16 | layout, language, sections, relevance, consistency 2 | 30 (17 per country) | 1,330 / 2,866 |
| Home office (Form 8829) | 17 | layout, language, sections, speed 2 | 41 per office | 856 / 3,171 (two offices) |
| Prior-year minimum tax credit (Form 8801) | 17 | language 1, speed 1 | 20 | 856 / 1,886 |
| Clean vehicle credit (Form 8936) | 17 | language, flow, speed, relevance 2 | 30 | 856 / 1,578 |
| Retirement savings credit (Form 8880) | 21 | relevance 2 | 8 | 1,061 / 1,086 |
| Mortgage interest credit (Form 8396) | 21 | language 2 | 26 | 856 / 856 (see capture gap) |

## Cross-form patterns

1. **Every form is offered to every filer.** Seven of the nine can only apply to a person with a business (home office,
   research, general business credit), a Schedule K-1 (passive losses), last year's alternative minimum tax (Form 8801), a
   mortgage credit certificate, or a vehicle contract signed by September 30, 2025. In each case the app already holds the
   deciding fact (Business income, K-1 statements, last year's return, Form 1098, the tax year). S7 is the rule most often
   broken in this batch.
2. **Two forms have no opening question and show everything** (Foreign tax credit: 1,330 px and 4 questions when no foreign
   tax exists; Retirement savings credit: 6 inputs, no income check). Passive losses has a question but shows four more
   sections around it. The other six open correctly with one yes/no in the first window (y = 346-366).
3. **"The app warns but keeps the boxes open."** Home office (Yes with no business), Savings credit ("You can't take the
   credit, so your contributions don't count." with five boxes below), Clean vehicle (11 amber "no credit" lines inside an
   open card), Passive losses (Add buttons that create cards with an empty select). Only Mortgage interest credit hides the
   rest after a knock-out - that is the pattern to copy.
4. **Last year's figures are retyped.** Form 8801 (up to 15 amounts from the 2025 Form 6251 / Schedule D), General business
   credit (the carryforward list), Passive losses (carried losses and basis), Mortgage interest credit (three carryforwards),
   Home office (two carryovers, asked twice), Foreign tax credit (carryover and "2025 excess limit"), Savings credit
   (withdrawals in 2024 and 2025, joint filing in those years). Where an import exists it is described in a pale note
   ("... is brought in when that box is blank") instead of being shown in the box with its source (S9).
5. **Labels are line numbers of a paper form** - 15 on Home office, all of Form 8801 ("Part III line 28"), the research
   credit's titles ("Items A and B", "(Section F)"), the General business credit's 70 select options ("Form 6765 - line 1c"),
   Mortgage interest credit carryforwards ("line 16 of the 2025 Form 8396"). Several refer to this year's form, which the
   user does not have, rather than to the paper they are copying from.
6. **No result line anywhere.** None of the nine forms tells the user the credit or deduction they will get, what is limited,
   or what carries to 2027 (S13). Savings credit lists what is "Counted for you" but not the total or the rate.
7. **Single-question cards with a Clear button** appear on six of the nine forms (Home office, Foreign tax credit x2,
   Research credit, Passive losses, Form 8801, Clean vehicle - S10), and three forms nest cards
   (Foreign tax credit three levels deep; Passive losses `section` inside `section`; Clean vehicle row-card in a section).
8. **Same frame defects on all nine**: content 993 px wide with no maximum (S2); sections 48 px apart (S19 says 32);
   borderless grey boxes 278-460 px wide for every data type, money left-aligned without $ (S15/S16); dates shown as
   YYYY-MM-DD; small PrimeNG radios (S17); static Reset / Save at the end of pages up to 3,171 px (S4); title is
   "Name (person)" with no plain purpose line under it (S1); pale grey notes (S22).
9. **Each component carries its own copy of the button and card styles** (`toolbar-button`, `section-remove`, `row-card`
   are redefined locally in at least five of the files read). General business credit forgot them, so its "Remove" and
   "Add a credit" are unstyled browser buttons, and it uses a native checkbox.
10. **Spouse copies.** Three joint-return spouse copies are one-question stubs that exist only to add one number to the
    other spouse's form (Form 8801: spouse's 2025 Form 2555 exclusion; Mortgage interest credit: spouse's extra interest;
    Clean vehicle: vehicles in the spouse's name). All three say "Family Head's screen". Passive losses' spouse copy keeps
    "Your basis ..." titles; Savings credit's says "Counted for you"; Home office's purpose sentence has a verb error
    ("your spouse used ... and figure").
11. **Help is long and cites sources.** Help files run 940-2,530 words per form (10-23 topics each), well over the 80-word
    target of S21; the research credit has the opposite problem (help texts "Line 39.", "See section 41(e).").
12. **Good patterns worth keeping**: Savings credit and Foreign tax credit list statement amounts with links ("Counted for
    you", "Added for you"); Home office answers its gate from Business income with a reason; Mortgage interest credit says
    "Most people have none" and hides sections after a knock-out; Clean vehicle and Home office show conditional questions
    only when a date or amount makes them relevant.

## Merge / split / move

- **Home office** -> a step of Business income (Schedule C); remove the gate (the method is already chosen there).
- **Suspended passive losses** -> rename "Schedule K-1 losses and limits", rebuild as one card per K-1, place next to the K-1
  statements / Incomes; hide without a K-1.
- **Research credit + General business credit** (with the other own-business credit screens outside this batch) -> one
  "Business credits" group visible only with a business, farm or K-1. General business credit renamed "Unused business
  credits from earlier years".
- **Carryforwards**: consider one "Carried over from last year" summary that shows, read-only, everything imported from the
  2025 return (Form 8801 line 26, Form 3800 leftovers, Form 8396 lines, home office, passive losses, foreign tax), each
  linking to its own form. Today each form asks separately and describes its import differently.
- **Clean vehicle credit** -> group with the other ended credits (Home energy, Alternative fuel refueling, Form 8834
  leftover); remove for 2027.
- **Joint-return spouse copies** of Form 8801, Mortgage interest credit and Clean vehicle credit -> fold the one question
  into the main form and drop the spouse sidebar item.
- **Mortgage interest credit** -> rename with "MCC"; group with home items; split "I have a certificate" from "I have unused
  credit from earlier years".
- No form in the batch needs splitting.

## Suggestions for the standard

- A named block **"verdict from known facts"**: checks with source and "change", then either the form or the reason it does
  not apply (Savings credit, Foreign tax credit simple case, Clean vehicle income test, Form 8801 from last year's return).
- **Knock-out rule**: when an answer rules the credit out, hide the remaining inputs and show a reason line with "change my
  answer" (extends S6/S7).
- **Dependent-form empty state**: when a form needs an entry elsewhere (a business, a K-1), show one line and a link, no
  inputs, and no Add button whose pick-list is empty.
- **Carry-forward amounts**: always imported; the value sits in the field with its source; when typed, the label names last
  year's line, not this year's.
- **"Copy from a paper" forms**: label = plain meaning + muted "(2025 Form X, line N)"; never ask the user to add lines.
- **Elections with a money consequence** (research credit section 280C, foreign tax accrual, AMT simplified method): show the
  consequence before the choice, never pre-select, say whether it is permanent.
- **Two-column amount tables** (Home office direct / indirect; foreign currency / U.S. dollars): one documented pattern.
- **Question polarity**: in a run of eligibility questions Yes always means "qualifies".
- **Long option lists**: name first, code second, common first, search matches both.
- **Year fields**: a select when the valid range is small; **VIN** as a field type.
- **Shared button and item-card styles** in the global stylesheet; no native buttons or checkboxes on input forms.
- **Section titles**: never repeated on a page ("The credit" twice on the research credit) and never a paper reference.

## Not checked

- Nothing was run live; no browser, build or server. Behaviour after typing, Save messages, keyboard order and focus are
  from code.
- Only the 1440x900 captures were looked at (not 1366 or 1920).
- **Capture gaps**: Mortgage interest credit's "expanded" capture answers Yes to "paid to a related person", which hides
  four of its five sections - those are described from code only. Clean vehicle's capture has no vehicle kind selected, so
  the new / used / commercial sub-paths are from code. Foreign tax credit, Savings credit and Passive losses were captured
  with no statements on file, so their statement-driven states ("Added for you", the no-Form-1116 election, per-K-1 rows)
  are from code.
- Help files were read fully only for Home office; the others were sampled (titles and a few entries).
- The intake YAMLs in `C:/us-tax/yamls/` were located but not compared field by field.
- Tax figures quoted in proposals (income limits for the savings credit, MSRP and income caps for the clean vehicle credit,
  the $300 / $600 foreign tax election, 20-year carryforward) come from the app's own help or labels and were not re-derived
  from IRS text; doubts are listed per form under `tax_wording_cautions`.
- Backend behaviour was not traced (for example whether one "amount at risk" is applied per activity, whether a Form 3800
  carryforward is imported, where Form 8801 line 26 is filled).
- `words_all_open` values are estimates (rendered characters / 6); speed figures are estimates and labelled as such.
- The spouse copies were checked from their default captures' metrics and from code, not viewed tile by tile; separate-return
  (MFS) variants were not seen.
