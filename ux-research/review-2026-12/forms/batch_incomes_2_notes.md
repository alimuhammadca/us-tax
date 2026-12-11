# Batch incomes_2 - notes across the 9 forms (2026-12-11, analysis only)

Forms: Farm income (Schedule F), IRA income, Depreciable assets (Form 4562), Archer MSA / LTC (Form 8853), Adoption expenses,
Installment sales (Form 6252), Farm income averaging (Schedule J), Foreign income, Income earned in a US territory.
One JSON each in `forms/json/taxpayer__<form_id>.json`. Screenshot tiles: `tiles/forms/incomes_2/`.

## Scores (1 poor - 5 good; sum of 7)

| Form | Layout | Language | Sections | Flow | Speed | Relevance | Consistency | Sum |
|---|---|---|---|---|---|---|---|---|
| IRA income | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 13 |
| Adoption expenses | 2 | 3 | 2 | 2 | 3 | 2 | 1 | 15 |
| Depreciable assets | 2 | 1 | 3 | 2 | 2 | 2 | 3 | 15 |
| Archer MSA / LTC | 3 | 2 | 2 | 2 | 2 | 2 | 3 | 16 |
| Farm income averaging | 3 | 1 | 3 | 2 | 2 | 2 | 3 | 16 |
| Farm income | 2 | 3 | 3 | 3 | 2 | 3 | 3 | 19 |
| Installment sales | 3 | 2 | 3 | 3 | 3 | 3 | 3 | 20 |
| Foreign income | 3 | 3 | 3 | 2 | 3 | 3 | 3 | 20 |
| Income earned in a US territory | 3 | 2 | 3 | 3 | 3 | 3 | 3 | 20 |

No form scores 4 or 5 on anything: the shared kit itself is below the standard (width, Yes/No control, date format, box styles).

## Patterns that repeat

1. **Seven of the nine forms are rare or very rare, yet all nine sit in every user's Incomes list** (Adoption is the first link,
   Archer MSA / LTC the second). For each, the app already holds a fact that says who needs it: a statement (Form 1099-R,
   1099-LTC, 1099-SA, W-2 code T / code R, W-2AS/GU/VI, 1099-PATR), another form (a farm, a business, a rental), the address, or
   last year's form. Each JSON has a `hide_rules` row "Whole form (sidebar item)". Only IRA income is common.
2. **One gate, then everything.** Each form opens with a single Yes/No (good, S3 met everywhere except Adoption at y = 500), but
   the Yes reveals all cards at once: 4 cards on Archer MSA whatever the product, 7+ on IRA, a 60-box farm, a 20-39 box asset.
   Second-level gates are missing. Proposed everywhere: a "which of these?" tick list or a "kind" picker as the second step.
3. **The gate is not answered from what the app knows.** Archer MSA says "Your Form 1099-LTC is entered - answer Yes."; IRA asks
   "Have you entered at least one Form 1099-R for an IRA?" under its own count; Territory ignores the address; Adoption shows the
   W-2 amount in a pill but still asks. Farm income, Depreciable assets and Installment sales do pre-answer from last year - the
   model to follow.
4. **The user is asked for the IRS classification instead of the fact.** "Activity code" (Farm), "Recovery period / Method /
   Convention" (Assets), "Kind of sale (Form 6252 line 1 code)" and "section 1250 / 1245" (Installment), "Which worksheet figured
   your 2023 tax?" (Averaging), "Which test is met?" (Foreign), "Exception number (01-24, or 99 ...)" (IRA), "bona fide resident"
   (Territory). In each case a plain question or a kind list lets the app derive the code.
5. **No result on screen.** Only Adoption shows an estimate and a limit meter; Farm shows the mileage amount; Territory shows a
   total. Farm profit, this year's depreciation, taxable part of an installment payment, saving from averaging, excluded foreign
   pay, taxable IRA amount (strip exists but only with statements) are invisible until the return is computed. S13 applies to all.
6. **Same facts on two or three screens**: vehicles and miles (Farm income, Business income, Depreciable assets); depreciation
   typed on the activity and figured on Depreciable assets; Archer MSA deduction (here and Income adjustments); HSA funding from an
   IRA (IRA and HSA); nondeductible IRA contributions (IRA and Income adjustments); the sold asset (Depreciable assets, Business
   property sales, Installment sales, Capital gain/loss); territory / foreign income amounts retyped from other income screens;
   exclude-vs-credit (Foreign income and Foreign tax credit); adoption on both spouse tabs.
7. **Notes explain the engine or route between forms** ("is reported on Form 4797 ...; ... on Schedule D", "Line 2b has an amount,
   so this year's line uses the Schedule D Tax Worksheet ...", "replaces an amount typed on Income adjustments", "(shown because
   of the Yes above)"). They should be cut; routing is the app's job.
8. **Two generations of UI in one batch.** Seven list-driven forms share one kit (three 298 px columns, upper-case sub-groups,
   round PrimeNG radios, grey borderless boxes next to white bordered selects, 'YYYY-MM-DD' dates, one help icon per field).
   IRA and Adoption are hand-built with their own controls (13 / 16 px browser radios, native date and number boxes, full-width
   943 px money boxes, '?' help buttons, own banners, badges, unstyled 'Add child'). IRA also has a forked spouse file.
9. **Repeated items are full open cards** (farms, assets, sales, insured persons, children, trips, absences, employers) in four
   slightly different shapes; only Adoption has the collapsed summary + Edit that S12 asks for.
10. **Help icon on every field** (115 on the farm capture, 58 on assets) - the icon stops marking the hard questions and doubles
    the tab stops.
11. **Person wording slips**: "Family Head" in the Foreign income cross-note; "whether you materially participated" on the spouse
    farm copy; third-person notes on Territory ("A bona fide resident ... files ..."); "this person" in a Foreign income label.

## Merge / split / move / rename

- **Farm income averaging** -> not a sidebar item; an optional last step of Farm income ("Spread a good farm year").
- **Depreciable assets** -> reached from inside each business / farm / rental ("Equipment, vehicles and buildings"); it is a
  deduction, not income. One vehicle record shared with Farm / Business income.
- **Farm income + Farm rental + Farm income averaging + farm assets** -> one "Farm" group.
- **Archer MSA / LTC** -> split by product: Archer / Medicare Advantage accounts next to HSA (Deductions / health); long-term care
  payments next to Other incomes. At minimum rename ("Medical savings accounts and long-term care") and hide by default.
- **Adoption expenses** -> Deductions and credits; one per return (not one per spouse tab); rename "Adoption".
- **Installment sales** -> one entry point "Things you sold" with Business property sales, Capital gain/loss and Like-kind
  exchanges, where "the buyer pays over several years" is a question; continuing sales become a one-number yearly update.
- **IRA income** -> "IRA withdrawals"; consider one "Retirement money" screen with Pension withdrawals (both start from Form
  1099-R). Move the Trump account block out. Merge taxpayer and spouse components.
- **Foreign income** -> rename "Working abroad" (it covers only Form 2555); cross-link with Foreign tax credit.
- **Income earned in a US territory** -> "Living in a U.S. territory", in Personal next to Address (it can change which return is
  filed).

## Suggestions for the standard

- S5: allow (and prefer) a "which of these did you have?" tick list when one form covers several things; and state that a gate
  the app can answer from a statement / address / other form MUST be answered by the app, with the source shown.
- New: **derive, show, allow change** - when a code or classification follows from a plain fact, ask the fact, show the derived
  value on one muted line, offer "change" (activity code, recovery period, property code, worksheet, qualifying test).
- New: **statement-first forms** open with the statements on file and what they say in words, not with a gate.
- New: **continuing item from last year** - facts read-only, only this year's numbers asked.
- New: **ledger list** for runs of 10+ money lines (label left, 160 px amount right, total below) and **tick-list-then-amounts**
  to shorten schedules.
- New: **result box** ("what this means for you") for forms whose answers change the outcome or which return is filed, and a
  standard place for "things you must do outside this app" (Form 8898, statements to attach).
- New: never ask whether the user "prepared a statement" the app can produce; never ask the user to count their own answers.
- New: optional tax-saving choices are offered with the expected benefit and the cost, not as a bare election.
- New: household-level forms exist once per return, not once per spouse tab.
- S12: add a table + one-open-item variant for lists that often exceed three items; require "pick from people / assets already
  on the return" as the first way to add an item.
- S13: one look for result lines, estimates and "limit used" meters (Adoption's are the only examples today).
- S17 / S18: no pre-ticked or tri-state checkboxes for elections; a choice between two tax treatments is two named options, not
  Yes/No on a compound sentence; "- optional" suffix becomes "(optional)".
- S21 / S22: give the note style a size and colour (today 15 px grey around #94a3b8); counts and zero amounts are never red.
- S25: say whether help icons are tab stops; cap help icons to fields that need them.
- S1: one component per form for both spouses.

## Possible defects noticed (details in each JSON)

- Depreciable assets: "Amortized costs" card open and usable while the gate is unanswered / No.
- Farm income: "Other expense" cards render under the VEHICLES heading; spouse copy's save message says "whether you materially
  participated".
- IRA income: "IRA tax basis and conversions" asks "Did you take money out of a Roth IRA this year?" after "No" to the gate, and a
  Yes there opens nothing (the Roth card needs gate = Yes).
- Adoption: sidebar "Adoption expenses" vs title "Adoption expenses and benefits"; zero employer benefits shown as a red pill;
  gate label measured with "??"; the same child can be entered on both spouse tabs.
- Farm income averaging: can be completed with no farm on the return.
- Foreign income: days asked twice and then cross-checked; user told to write "Claiming Waiver" on a generated form.
- Territory: purpose text names two territories, the gate five; "US" / "U.S." / "CNMI" / "USVI" mixed.
- Archer MSA: stored keys carry 2024 / 2025 in their names for 2025 / 2026 facts.

## What I did not check

- No browser, no live app: keyboard order, focus, screen-reader output and real validation behaviour were not tested.
- Screenshots: every default and the first tiles of every expanded capture were viewed; later tiles that repeat an item (Farm 2,
  Asset 2, Sale 2, the tails of Adoption, Archer MSA, Foreign income and Averaging) were spot-checked or not opened. The Territory
  capture stops at the territory select, the Foreign income capture leaves both main choices unpicked, the IRA capture has no
  statement and no "less common" block open - those parts are "from code, not seen" in the JSON.
- Templates and field lists were read in full for the seven list-driven forms; IRA (1,396 template lines) and Adoption (981) were
  read as a complete text-and-condition outline, not line by line; the IRA spouse file was compared by a diff of visible strings.
- Help-modal texts (`data/*-help.ts`) were not read one by one; intake YAMLs were located but not compared field by field.
- Word counts in `counts.words_all_open` are estimates from the captured text length; frequencies in `who_needs_it` and all
  click / typing counts in `speed` are estimates and labelled so.
- Tax wording: proposals were checked against what the screens and code state, not re-derived from the 2026 IRS instructions;
  doubts are listed per form under `tax_wording_cautions`.
