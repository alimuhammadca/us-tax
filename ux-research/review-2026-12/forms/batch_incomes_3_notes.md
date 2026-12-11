# Batch incomes_3 - cross-form notes (2026-12-11, analysis only)

Forms (family-head tab; spouse copies noted inside each JSON under `spouse_copy`):

| Form id | Sidebar label | Avg score (of 5) | Closed / open height | Questions closed / open |
|---|---|---|---|---|
| `16-tax-taxpayer` | Other tax items | 1.9 | 3,005 / 5,268 px | 34 / 72 |
| `employment-taxpayer` | Employment | 1.9 | 935 / 1,605 px | 6 / 19 |
| `capital-gain-loss-taxpayer` | Capital gain/loss | 2.3 | 856 / 7,117 px | 1 / 89 |
| `medicaid-waiver-taxpayer` | Medicaid waiver payments | 2.3 | 856 / 977 px (capture stopped early) | 1 / about 20 |
| `tips-taxpayer` | Tips | 2.4 | 856 / 3,718 px (3 empty employer cards) | 1 / 14 per employer |
| `treaty-positions-taxpayer` | Tax treaty positions (Form 8833) | 2.6 | 856 / 2,495 px | 1 / 14 per position |
| `dividend-income-taxpayer` | Dividend income | 2.7 | 856 / 2,750 px | 1 / 30 |
| `hsa-taxpayer` | HSA (Form 8889) | 2.9 | 856 / 2,387 px | 1 / 31 |
| `social-security-benefits-taxpayer` | Social Security benefits | 3.1 | 856 / 3,137 px | 1 / 28 |

Files: `forms/json/taxpayer__<form_id>.json` (9 files, all validated as JSON and against the schema keys).
Scores are against `_standard.md`; none reaches 4 on relevance.

## Patterns across the batch

### P1. A good first question, then everything opens at once
Eight of the nine forms open with a single applicability question in the first window (y = 322 to 423) - the standard's S3
and S5 are nearly met. The problem starts after Yes: every remaining card opens together, common and rare alike.
- Dividend income: 4 rare cards always open (two of them start with the words "Rarely needed").
- Social Security: 3 rare cards (terrorist-attack disability, Canada / Germany, living abroad) + "Filing separately".
- HSA: "Earlier years" (5 rare questions) before "Withdrawals"; Archer MSA and IRA transfer boxes for everyone.
- Capital gain/loss: "Return of capital" and "Less common situations" (21 fields) always open.
- Employment: deferred compensation, household work, incarceration, chapter 11 for every wage earner.
- Other tax items: no first question at all - 8 cards, 34 questions on arrival.
One fix covers all: a closed **"Anything unusual? Tick any that apply"** list at the end of the common part; each tick opens
its block; pre-tick when data exists. Proposed concretely in every JSON (`proposed_structure`).

### P2. Questions about statements that the app can answer itself
- "Did you get a Form X?" / "Have you entered it under Statements?" pairs: Social Security (4 + 1), Capital gain/loss (8 + 1).
- "Have you entered every Form ... you received? *" (required): Dividend, Social Security, Capital gain/loss. On Dividend it
  accepts Yes while the screen shows "Forms 1099-DIV: 0".
- "Does this amount look correct?" under statement totals: Dividend (2), Employment (incarceration amount).
- Red count pills at zero ("Forms SSA-1099: 0", "Forms 1099-DIV: 0") read as errors.
- Header pill "Forms W-2 (Wage and Tax Statement) on file: 1" on Employment, Tips and Medicaid counts every W-2, relevant or
  not.
All of these should become one standard **statements block**: a list of the statements that feed the form (payer, key
amounts, open link), a total, Add buttons; when empty, a plain empty state with the Add buttons. No confirmations.

### P3. Routing questions asked of the user
The forms ask the user to do the program's routing: Capital gain/loss "What happened in 2026" (7 Yes/No such as "Is there an
amount in box 2b, 2c or 2d of a Form 1099-DIV?", note: "These decide whether Schedule D is needed"); Employment error "required
to determine whether wages route through line 1a or 1b"; Medicaid "Self-employment check"; Social Security "Do you want to
figure that part using the earlier year's income?"; manual sale "Reporting category (Form 8949 box)" A-L and "Adjustment
code" B-Z. Ask the fact, derive the route, show the result.

### P4. Statement data typed or fetched by hand
- Tips: the W-2 picker ("Bring into form") sits below the employer cards and the Add button; box 8 and box 7 could start
  and fill the card.
- Medicaid: generic picker of all W-2 / 1099 forms; brought-in amount lands in the wrong field and a note tells the user to
  move it; W-2 box 12 code II is the natural trigger.
- HSA: override boxes ("- only to correct the Form W-2 amount", "- only if a Form 1099-SA is missing or wrong") without the
  statement value beside them.
- Treaty positions: payer name, number, address typed although a statement has them.
- Capital gain/loss: return-of-capital rows behind a "Fill from your Forms 1099-DIV" button; loss carryover asked although
  last year's return may be in the app.
- Good models to copy: Social Security and HSA statement lists with links; Employment's "Answered Yes based on 1 Form W-2";
  HSA year-end value "Filled in from your Form 5498-SA box 5"; Capital gain/loss employer-share pick-lists.

### P5. No result lines
None of the nine forms shows what the answers add up to (S13): wages total, tips added to income, HSA limit and deduction,
taxed part of benefits, total / qualified dividends, net gain or loss and loss carried forward, home-sale exclusion. Medicaid's
"Totals across all payers so far" is the only running total in the batch. Notes instead describe the rule ("Up to 85% of them
can be taxed", "Money used for medical costs isn't taxed; the rest is income plus a 20% additional tax").

### P6. Two build generations, visibly different
- Hand-built (Employment, Tips, Medicaid; partly Dividend): browser radios of 13 or 16 px, own grey/amber/blue boxes, 0 px
  between questions (Employment, Dividend grids, Tips card rows), 16 px black intros or labels, red text "Remove".
- List-driven (HSA, Treaty, Other tax items, Social Security, Capital gain/loss): one kit - 20 px rings, cards, pill
  buttons - but full-width cards, 460 / 943 px money boxes, 48 px gaps, pale grey section intros (Social Security, Capital
  gain/loss), Clear on every card including single-question gate cards.
- Employment has the worst rendering in the batch: the "Chapter 11 bankruptcy" section falls outside the styled area and the
  Yes/No option text is nearly invisible.

### P7. Spouse copies
- One shared component (wording switched): HSA, Treaty positions, Other tax items. Dependent copies of Employment, Tips,
  Medicaid and Capital gain/loss also reuse the family-head file.
- Separate hand-copied files: Employment, Tips, Medicaid, Dividend, Social Security, Capital gain/loss. Social Security has
  drifted (different questions, 2,340 vs 3,137 px); Employment and Medicaid spouse files add a `canEdit` disabled state.
- Household-level content repeated per person: Other tax items (Form 8960 lines "enter those on one copy only"), home sales
  on a joint return, Social Security back-payment rows with a "Whose benefits" selector on a per-person form.

### P8. Language
- Titles that name our logic or the law: "Screening", "Self-employment check", "Earned-income election" (Medicaid);
  "Treaty-based return position"; "Section 962 election", "Section 965(i) deferred tax"; "Eligibility" (HSA).
- Labels that are form lines: Treaty positions (all), Other tax items ("Line 13h - section 409A additional tax"), Capital
  gain/loss ("worksheet line 8"), Other tax items farmland ("Schedule A line 9 - gross sales price").
- Gating written into label suffixes: "- optional", "- only if ...", "- needed only for an excess" (HSA, Social Security,
  Other tax items "Or: ...").
- Sign conventions in labels: "(negative if it lowers the tax)", "(a negative amount for a loss)", "can be negative".
- "figure" / "compute" in user text: HSA intro, Dividend intro, Capital gain/loss intro, Social Security notes; "the return
  will not compute" five times on Medicaid and twice on Tips.
- Full form titles repeated: "Forms W-2 (Wage and Tax Statement)" 9 times in Employment's first window.

## Merge / split / move suggestions

| Form | Suggestion |
|---|---|
| Other tax items | **Dissolve.** Education-credit pay-back -> Education credits (triggered by Form 1098-T box 4, amount computed). Farmland installment election -> own screen beside Farm income. PFIC + section 962 + section 965 -> "Foreign investments", shown on trigger. Partnership audit adjustment + odd Schedule 2 lines + Form 8960 adjustments -> "Rare extra taxes", once per return, as a 6-line checklist with a repeatable "which tax / amount" row. |
| Capital gain/loss | **Split.** Keep sales, home sales, loss carried over, fund payouts as "Sales of investments and property". Move futures / straddles (Form 6781) and opportunity-fund investments to their own screens behind a less-common tick. Consider "Sold your home" as its own item, one list per joint return. |
| Tips | Rename "Tips not on your W-2"; hide for people without wages; could become a block opened from Employment. Link to the 2026 tips deduction (Additional deductions). |
| Employment | Stay first in Incomes; open with the W-2 list; absorb the entry point for "Missing or wrong W-2"; candidates to join its tick list: strike pay and foreign-employer pay from Other earned income (earlier finding IN-4). |
| Medicaid waiver payments | Stay, hidden unless a W-2 has box 12 code II or a caregiver scenario is ticked. |
| HSA | Move from Incomes to Deductions (or a Health group); remove the duplicate HSA amount on Income adjustments. |
| Tax treaty positions | Move to a "Foreign / less common" group with Foreign income and Income earned in a US territory; hidden unless triggered. |
| Dividend income | Stay beside Interest income; align both to one pattern (statements block + tick list); one nominee block per Form 1099-DIV shared with capital gain distributions. |
| Social Security benefits | Stay; near the top for people 62+ or with an SSA-1099. |

All six separate spouse files in this batch should be retired in favour of the shared component.

## Suggestions for the standard (collected from the nine JSONs)
1. **Statements block** (new rule): every statement-driven form opens with the list of statements feeding it (payer, key
   amounts, open link, total, Add). Empty state = plain sentence + Add buttons. Never ask whether a statement was received or
   entered; never "Does this look correct?"; never a red zero count.
2. **"Anything unusual? Tick any that apply"** as the concrete form of S6's "less common situations": closed, at the end of
   the common part, pre-ticked when data exists, each tick opens its block directly below.
3. **No routing questions**: a form may not ask a "did you have X" question whose answer is on a statement, on another form
   or in last year's return (sharpen S8); never ask for an IRS code, box letter or line number - ask the fact, show the code
   as a result.
4. **Result line on every money form** (extend S13): total, taxed part, limit, carried-forward amount.
5. **A question that opens rows is followed immediately by those rows** (Social Security back payments).
6. **Statement pickers come before the empty state and the Add button**, and list only statements with a matching marker
   (a box code), not every statement of that type.
7. **No gating in label suffixes** ("- optional", "- only if ..."); hide the field or mark "(optional)" the one standard way.
8. **No sign conventions in labels**; ask direction in words (gain / loss, raises / lowers) with a positive amount.
9. **Override boxes**: show the statement or computed value as read-only with "change"; an explicit "I already have the
   final figure" branch instead of "Or:" fields beside detailed inputs.
10. **Elections / method choices**: default to "use whichever is better", show the money difference after Compute.
11. **Hand-offs to another form**: one line + one button, never instructions for the other screen.
12. **Household-level questions once per return**, never on both spouses' tabs; a per-person form has no "whose" selector.
13. **Section intro text uses the note style** - never larger than the question text, and at least 4.5:1 contrast (pale
    grey intros on the list-driven kit fail by eye).
14. **Two rows with identical labels are not allowed**; use a repeatable row with a distinguishing choice.
15. **Length rule**: a form over about 3 screens fully open must split specialist topics into their own screens; a fixed
    grid of more than about six optional amounts becomes a repeatable "kind + amount" row.
16. **A required star may not sit on a question whose common answer is No** (Employment: missing W-2, household work).
17. Field kit additions: country pick-list; month-by-month chart with a start / end helper; year pick-list.
18. Heading levels: item-card titles are not the same heading level as sub-group titles (Capital gain/loss uses H5 for both).

## Owner decisions raised (also listed per form under `open_questions_for_owner`)
- Remove the required "Have you entered every Form ...?" confirmations (Dividend, Social Security, Capital gain/loss)?
- Remove fields the return does not use: Medicaid "Note to self", Tips "Describe your records", Dividend nominee "Will you
  give / file" questions?
- Dissolve Other tax items; turn its 22 fixed Schedule 2 boxes into a repeatable row; make PFIC repeatable?
- Derive Capital gain/loss routing answers and the Form 8949 box instead of asking?
- Choose the Social Security back-payment method automatically when it lowers the tax?
- Defaults: Medicaid "already inside box 1" = 0 when box 12 shows code II; Tips "reported to employer" from W-2 box 7?
- Sidebar moves: HSA to Deductions; Treaty positions to a foreign group; Tips renamed or folded into Employment.
- Treaty positions: the intro's example (a foreign pension) may be a claim that needs no Form 8833 under the form's own
  instructions - wording to be checked against the IRS text before any rewrite.

## Possible defects noticed (details in each JSON)
- Employment: "Chapter 11 bankruptcy" section renders outside the styled form area; Yes/No option text nearly invisible;
  "$3000" without a separator; dependent copy says "you".
- Dividend: "entered every Form 1099-DIV" accepts Yes with zero forms; holding-period result sentence shown with $0.00 before
  any data; missing row gaps.
- Tips: every card says the W-2 "will be read" whenever any W-2 exists (`hasMatchingW2()` checks the form, not the card);
  W-2 picker below three empty cards; two Add buttons with different labels.
- Social Security: "Filing separately" shown when the filing status is not set; back-payment rows far from their gate; a
  per-person form with a "Whose benefits" selector; spouse copy drift.
- Other tax items: Schedule 2 boxes out of line order (19a, 19b, then 10, 12) and two-part lines split across rows; only one
  PFIC can be entered; detailed inputs and "figured another way" overrides can both be filled.
- HSA: with statements on file the form says "answer Yes" instead of answering; "Part paid out after turning 65 ..." shows
  while the exception question is still blank.
- Treaty positions: label "What is the item?" points at a non-control id; amount and item type share one help entry.
- Capital gain/loss: "Return of capital" and "Less common situations" open with no data; tick "VARIOUS" leaves a hole in the
  row; H5 used for two levels; a jointly owned home can be entered on both tabs.
- Medicaid / Treaty: help icons are focusable but bind only a click handler in the template (keyboard not tested).

## What was not checked
- No browser, no live app: keyboard order, focus, real contrast values and hover states were not tested. Contrast remarks
  are by eye from the screenshots.
- Captures answer every gate Yes with an almost empty account (one Form W-2, no 1099s), so states **with statements on
  file** (Dividend totals, Social Security list, HSA lists, Capital gain/loss list, home sales, employer shares) were read
  from code only. Medicaid's capture stopped at the Schedule C hand-off, so its payer rows and later sections are from code.
- Tiles viewed: Medicaid expanded; Employment expanded (2); Tips expanded 0-1; HSA expanded (2); Treaty expanded 0; Social
  Security expanded 0-1; Dividend expanded 0-1; Other tax items default 0-1; Capital gain/loss expanded 0-1. The remaining
  tiles (lower parts of Tips, Treaty, Social Security, Dividend footers; Other tax items expanded; Capital gain/loss below
  2,800 px) were covered from code and metrics, not looked at. Spouse captures were compared by height and by template diff
  or section titles, not viewed.
- Help modal texts (`src/app/data/*-help.ts`) were read by title or not at all; the note / label rewrites cover on-screen
  text only.
- Intake specs in `yamls/` were opened only for Medicaid (first 60 lines); the others were not compared with the screens.
- Word counts (`words_all_open`) are estimates from the captured character counts (Medicaid from the earlier code count).
  Click / typing counts under `speed` are estimates.
- Tax wording: proposed plain labels were not checked against the IRS instructions line by line; doubts are listed per form
  under `tax_wording_cautions` and need that check before any rewrite ships.
- Whether Additional deductions re-asks tip amounts, whether the backend accepts more than one PFIC or dedupes a home sale
  entered on both tabs, and whether the prior-year import carries Form 8833 or HSA carryovers were not verified.
