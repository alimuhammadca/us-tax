# Batch incomes_1 - notes across the 9 forms (2026-12-11, analysis only)

Forms: Business income (Schedule C), Farm rental (Form 4835), Income adjustments, Other incomes, Self-employment tax
options, Household employees (Schedule H), Low-income housing credit recapture (Form 8611), Mortgage subsidy recapture
(Form 8828), Interest income. One JSON each under `forms/json/taxpayer__<form_id>.json`. Tiles: `tiles/forms/incomes_1/`.

## Scores (1 poor - 5 good; sum of 7)

| Form | Layout | Language | Sections | Flow | Speed | Relevance | Consistency | Sum |
|---|---|---|---|---|---|---|---|---|
| Interest income | 2 | 3 | 2 | 2 | 2 | 2 | 1 | 14 |
| Business income | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 15 |
| Other incomes | 3 | 2 | 2 | 2 | 2 | 2 | 3 | 16 |
| Self-employment tax options | 3 | 2 | 2 | 2 | 3 | 1 | 3 | 16 |
| Form 8611 | 3 | 1 | 3 | 2 | 3 | 1 | 3 | 16 |
| Form 8828 | 3 | 2 | 3 | 2 | 3 | 1 | 3 | 17 |
| Farm rental | 3 | 2 | 3 | 3 | 2 | 2 | 3 | 18 |
| Income adjustments | 3 | 3 | 2 | 2 | 3 | 2 | 3 | 18 |
| Household employees | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 21 |

No form scores above 3 on any axis: all nine share the same page frame departures (below), so "consistency 3" means
"consistent with each other, not with the standard".

## Patterns seen on all (or nearly all) nine

1. **One gate, then everything.** Eight forms open with a single boxed Yes/No (good first window: first control at
   346-383 px). After Yes the whole form opens at once. Measured all-open heights: Business income 8,709 px (two
   businesses), Farm rental 4,530, Income adjustments 3,630, Other incomes 2,968, SE tax options 2,587, Schedule H 2,394,
   Form 8611 2,123, Form 8828 1,479. Only three places hold rare content back: "Add cost of goods sold" (Business income),
   "Do any of the less common adjustments ... apply" (Income adjustments, Interest), "Show less common amounts (Forms 2555,
   8853, ...)" (Other incomes) - three different mechanisms.
2. **The gate card is a section holding one Yes/No with a Clear button** (S10) on every form.
3. **Bundle forms use a long sentence as gate.** Income adjustments (31 words), Other incomes (40 words), SE tax options
   ("Do any special self-employment tax situations apply to you?"). A tick list ("Which of these apply?" + "None of
   these") would open only the needed blocks.
4. **Bookkeeping and routing questions.** Other incomes: up to 5 Yes/No about whether forms were received and entered,
   plus 2 routing questions. Interest: a routing question before the gate, "entered every statement?", and "Does this
   amount look correct?" per box. The app already knows which statements exist.
5. **Labels worded as "not on an entered statement" with a line number at the end** (Other incomes 20 labels, Income
   adjustments 3, Interest 6). Statement amounts are not shown where the question is asked, so the user cannot tell
   what "not on a statement" leaves. S9 wants the statement amount shown, then "anything else?".
6. **Form line numbers in labels**: Form 8828 (15 of 18 labels), Form 8611 (8), Other incomes (20), Farm rental (1),
   SE tax options (1). Form numbers in sidebar labels: 5 of 9.
7. **Same visual departures from the standard on every form** (measured): content 993 px wide with no max width (S2);
   amount and text boxes 298 px in three equal columns whatever the value (S15); boxes are grey fills with 0 px border
   while dropdowns and date buttons are bordered (S16); Yes/No is a radio pair (S17); the help icon of a Yes/No question
   sits at the right edge of the row, up to 940 px from the text; a wrapped label pushes its box 17 px below its
   neighbours; dates show YYYY-MM-DD; Reset / Save at page end, not sticky (S4); section gap 48 px (S19 says 32).
8. **One help icon per field**: 155 on Business income, 97 on Farm rental, 35 on Other incomes. In the templates read
   they are `<i role="button" tabindex="0">` with a click handler only (no key handler seen) - to verify live.
9. **No running result** on any of the list-driven forms (profit of a business, net farm rent, household employment
   tax, other income total). Only Interest has an "estimated" bar, and Forms 8611 / 8828 a small grey result sentence.
10. **Required marks**: gates end in " *" on 6 forms (Business income, Farm rental, Income adjustments, Other incomes,
    SE tax options, Interest) and not on 3 (Schedule H, 8611, 8828) although all report an unanswered gate at save.
    Required fields inside items are never marked.
11. **Good things to keep**: save-partial with "Saved. Still to answer before the return can be computed: ..."; gate
    auto-answered from statements (Business income, Interest); last year's items offered ("Add the 2 businesses from
    2025"); W-2 box 13 pre-answers the workplace-plan question; filing-status facts used silently (joint venture, community
    share, student loan for married filing separately); per-employee result notes on Schedule H; Remove with confirmation.
12. **Person wording** is handled by one component per form for 6 forms; Other incomes and Interest keep two copied
    component files each (family head / spouse), and Interest's two copies differ in content.

## Possible defects found (details in the JSON files)

- Interest: "Are you reporting interest earned in a business or self-employment activity?" = Yes hides the main gate
  and every interest section; the bar still shows "$0.00" and "PROGRESS 1 of 1 sections". (Seen.)
- Income adjustments: "Miles driven after June 30, 2026" is a money box (0.00) beside a whole-number miles box. (Seen;
  cause at form-income-adjustments.component.ts:451.)
- Income adjustments: the "Less common adjustments" Yes/No touches the first amount row (0 px gap). (Seen.)
- Business income: save warning says "whether you materially participated" on the spouse copy; the transportation-meals
  question renders away from the meals box. (From code.)
- Other incomes: Amount box 14 px lower than Description in an "Other income not listed" item (seen); save warning
  "the amount of line 8z item 1".
- SE tax options: "Carried over from last year" shows before the gate is answered and when it is No.
- Form 8828: only a pre-1991 warning; no 9-year cut-off message found in the component (not verified in the helper).
- Schedule H: the same employee can be entered on both spouses' copies.

## Merge / split / move

| Form | Recommendation |
|---|---|
| Income adjustments | Move to Deductions; rename ("Deductions you can take without itemizing"); take the HSA and Archer MSA boxes off it; merge its two IRA cards. |
| Self-employment tax options | Split: the three carryovers go to Business income / Farm income / Depreciable assets; the rest becomes a trigger-shown form for ministers and special cases (or a less-common block of Business income). |
| Farm rental | Move beside or inside Rental & royalty income as a kind of rental; hide unless triggered. |
| Form 8611, Form 8828 | Out of Incomes (they are added taxes) and out of the default list; 8828 as a follow-up of a home sale, 8611 from a Schedule K-1 or a rare-situations list. |
| Household employees | Out of Incomes (employer tax); one per household instead of a copy per spouse. |
| Other incomes | Stay, renamed "Other income", last in the list; remove the statements and routing cards; cancelled-debt block as its own step. |
| Interest income | Stay; foreign accounts (Schedule B Part III) to one household-level screen; one component for both spouses. |
| Business income | Stay, renamed "Self-employment and business"; shown when self-employment is selected or a 1099-NEC / 1099-K exists; stepped editor per business. |

Four of the nine (Farm rental, SE tax options, 8611, 8828) should not be in an ordinary filer's list at all; two more
(Business income, Schedule H) only on a trigger.

## Facts asked in more than one place (this batch)

- At-risk loss carryover: Business income (per business) and SE tax options.
- Form 4361 ministry exemption: Business income and SE tax options.
- "Are you self-employed?": Other incomes vs the Business / Farm gates. Business interest: Interest vs Business income.
- HSA and Archer MSA contributions: Income adjustments vs their own screens. Foreign housing deduction: Income
  adjustments vs Foreign income.
- Traditional IRA contributions: twice inside Income adjustments ("to deduct" and "Put into traditional IRAs").
- Jury duty pay and Olympic prize money: Other incomes (income) and Income adjustments (offset).
- Depreciation: Business income / Farm rental vs Depreciable assets.
- Home sale figures: Form 8828 vs Capital gain/loss. Foreign accounts: Interest of each spouse (and possibly
  Dividends / Form 8938 - not checked).
- Household employee: both spouses' Schedule H; care provider on Child and dependent care.

## Suggestions for the standard

1. Allow a **tick-list opener** as the alternative to S5 for bundle forms ("Which of these apply to you?" with "None of
   these"); each tick opens one block.
2. **Statement-fed form pattern** (interest, other income, adjustments): known amounts first as read-only lines with the
   source named; then "Anything else not on a form?"; less common last. Never ask whether a statement was received or
   entered; never ask the user to confirm a statement total.
3. **Trigger-only forms**: a form with no general audience is listed only when a statement, a prior-year fact or a
   scenario calls for it; say what the triggers are for each such form.
4. **Long amount lists** (10 or more money lines): one column, label left, amount right-aligned, common lines first,
   "More types" disclosure, "Other" as description + amount rows (no card per row).
5. **Per-item summary and running result** for multi-item forms (business, farm, employee): collapsed card with name
   and result; a visible total before Save. A form that works out a tax shows the estimate.
6. **Early exit**: as soon as answers show nothing is owed or the form does not apply, say so and stop asking.
7. **Never ask for a tax result** the app can work out ("contributions to deduct", "taxable part"); if an override is
   kept, it lives under less common as "use my own number" and names the owning screen.
8. **Expert-only forms copied from another IRS form** (8611, the lender-notice part of 8828): keep the source's terms,
   say "copy from <paper>, line N", name the paper in the group heading; do not attempt loose plain rewrites of defined
   terms.
9. **Placeholders** must read as examples ("e.g. ..."), never as a bare realistic value in the same box style.
10. **Required**: one mark for gates and for required answers inside items; the save message links to each missing field.
11. **Household-level questions** (foreign accounts, household employer) are asked once, outside per-person forms.
12. **Identifiers last**: EIN, BIN, issuer and lender details are asked after the numbers and only when the result
    needs them (but always collected when the form is filed).
13. A routing question may never hide inputs the user might still need.

## What was not checked

- **Interest income, normal path**: the "expanded" capture answered Yes to the business-interest question, which hides
  six of the nine sections. Those sections are described from the template only; a new capture with that question
  answered No is needed for layout findings.
- Statement-driven states on every form (statement rows, pick lists, fill notes, carry-forward buttons, cancelled-debt
  and 529 blocks, Schedule H state cards, Form 8611 owner path and worksheet): from code, not seen - the test account
  has no such statements and the captures took one branch.
- Follow-ups that appear only after an amount is typed (Income adjustments, Business income meals / wages).
- Second-item tiles (business 2, farm rental 2) and a few bottom tiles were not opened; same layout as the first.
- Help texts: subtitles and gate help read; the full help files (about 110 entries for Business income) sampled only.
- The intake YAML specs in `yamls/` were located but not compared field by field.
- Keyboard, focus and screen-reader behaviour: template reading only, nothing tested live (no browser, per the brief).
- 1366 and 1920 widths: captures are 1440 only.
- Sibling forms named as owners of duplicated facts (Farm income, Depreciable assets, Prior-year carryovers, Dividend
  income, Form 8938, Mortgage interest credit, Capital gain/loss) belong to other batches and were not opened.
- Tax thresholds quoted from the screens ($2,000 Forms 1099, $3,000 / $1,000 Schedule H, $350 educator, 9 years for
  Form 8828) were not verified against IRS texts; proposed plain wordings carry cautions in each JSON.
