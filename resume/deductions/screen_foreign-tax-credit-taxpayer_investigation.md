# Tax paid to other countries, Form 1116 (`foreign-tax-credit-taxpayer`) - read-only investigation (2026-12-19)

Sources: review page `taxpayer__foreign-tax-credit-taxpayer.md`; `us-tax-ui/src/app/forms/form-foreign-tax-credit.component.ts` (794 lines),
`data/foreign-tax-credit-help.ts` (179); backend `TaxReturnComputeService` ~45490-45600 (computeForm1116), :31196 (AMT status),
`Form1116Inputs.java` (:443 `claimsCredit`), `personal/ForeignTaxCreditMapper.java`; yaml `foreign-tax-credit-{taxpayer,spouse}.yaml`.
IRS: **2026 Instructions for Form 1116 (draft)** `docs/books/2026/i1116.pdf`; 2026 Form 1116. TurboTax static fdi484/488/494/498-501/527/531;
H&R Block `F1116KB.cxml`. Sidebar/heading already "Tax paid to other countries" (`screen-names.data.ts:192`, component :85).

Since the review: P1 (2026-12-12) hides Paid or accrued, the asset basis and the AMT section until a statement row or an income card exists
(:504-516); the legacy box now reads "Total foreign tax (not split by kind)" (:295). Still always shown: the statements section and
"Credit or deduction" (`asksChoice` :496-498 has no foreign-tax test).

Spouse copy `foreign-tax-credit-spouse`: same component, `spouse<Name>` keys and `spouseForeignIncomeSources`. Joint return: no credit /
deduction, election or AMT (one per return, Family Head), a note instead; keeps her statements list, Paid or accrued and her own income
cards. Two returns (MFS / married HOH apart): full copy.

## A. Possible defects

| # | Item | Verdict | Evidence |
|---|---|---|---|
| A1 | Empty state still asks questions that cannot matter | PARTLY FIXED | P1 hid 3 of 4; "How do you want to use the foreign taxes?" still shows with no foreign tax anywhere (:127, `asksChoice`). Compute: unanswered = credit when there is any foreign tax (`Form1116Inputs.claimsCredit` :443-451), so the question is never needed to start. |
| A2 | Legacy label "an older entry - better split above" | ALREADY FIXED | :295 "Total foreign tax (not split by kind)", shown only when a saved value exists. |
| A3 | 20 tax boxes without help icon | REAL (small) | :287-309 - only the group line has one icon. |
| A4 | "Still to answer" by position | ALREADY FIXED (P4) | `sourceTitle` (:518) = the card's own title. |
| A5 | Spouse joint note garbled | REAL (new) | :154-156 renders "the choice is made once, on the the "Tax paid to other countries" screen on the Family Head's tab screen." (link text already contains "the ... screen"). |
| A6 | Credit / deduction and AMT history use PrimeNG radios, not the shared control | REAL (consistency) | :137-146, :345-351. Credit/deduct is a two-answer choice (S28 one question, two equal answers); AMT is a 3-way choice (S59 rows). |
| A7 | AMT history asked whenever there is foreign tax, not only when AMT applies | REAL | `showsAmt` :513-516. Compute reads it only inside the AMT Form 1116 path (:31196). TT asks only "Because you're subject to the alternative minimum tax" (fdi498); HRB shows the AMT copy only with "you owe $ AMT". |
| A8 | Election conditions: Schedule K-3 is a qualified payee statement, but K-3 tax is entered as typed rows, which blocks the election | REAL (check) | i1116 2026: "Qualified payee statements include Form 1099-DIV, Form 1099-INT, Schedule K-1 (Form 1041), Schedule K-3 (Form 1065), Schedule K-3 (Form 1120-S)". UI `typedTax` (:537-540) and compute `typedBeyondStatements` fail the election for any typed passive tax beyond statements. Example: 1099-DIV $40 + K-3 passive $60, joint: IRS allows the no-1116 election ($100 <= $600); app forces the full Form 1116 (same credit in most cases, but extra inputs and a carryover track). Compute side not traced fully (`Form1116Inputs.K1065` exists). |
| A9 | Statements note names K-1 (1065/1120-S) though their foreign tax is no longer read | REAL (wording) | empty-state :94 lists "Schedule K-1 (Form 1065, Form 1120-S or Form 1041)"; code reads only K-1 (1041) box 14 code B (:626-631). |
| A10 | Accrual warning shown only after Yes | REAL | :182. Rule: permanent elections show the consequence before the choice. |
| A11 | Both currencies asked always (5 + 5 boxes) | REAL (UX) | :284-309. Help :145/:153 says with accrual the dollars can be left blank and are worked out at the yearly average rate - so paid -> dollars needed; accrued -> foreign currency enough. Show the one that is needed. |
| A12 | Local CSS (3-col `ftc-row`, `.warn`, `.field-warning`, nested `.country-card`) | REAL (consistency) | styles :378-397; card-in-card-in-card (S10). |
| A13 | yaml drift | REAL (docs) | taxpayer yaml lacks `section904b6Inventory`, `ptepDistributionTaxesUsd/ForeignCurrency`, `ptepGroupCode` (V646), `fundAdjustedBasis` (V605); header still says K-1 (Form 1065) box 21 is added automatically (stopped 2026-12-01, :626-628). Mapper covers every key. |
| A14 | Help header cites 2025 instructions | REAL (comment) | help.ts:3-9. |
| A15 | Deduct link "Standard or itemized deductions (line 6)" | NOT REAL as tax (Schedule A line 6 is right) | interaction: that screen is being rebuilt (branch screen-dd1); the link target and the "line 6" text must follow it. |

Tax wording verified (2026 i1116): $300 / $600 joint limit; 16 days within the 31-day period; election = no carryover to or from the year;
deduction vs credit applies to all foreign taxes of the year; accrual binds later years - help correct on each. Not verified: whether a
joint return's accrual choice is one per return (the app keeps one per person; compute `Form1116AccrualElection` per role).

## B. Not-checked states (from code)
- Statements present: "Added for you:" list with links, amount and country; per 1099-DIV "Foreign-source part of box 1a" (blank = all,
  capped with a warning); per 1099-DIV / 1099-INT "adjusted basis in this fund/account (for investment interest)" - always shown, though it
  matters only with investment interest (line 4b) -> hide without Form 4952 interest.
- Election section: household statement tax > 0 and <= limit, no territory exclusion, nothing typed -> one amber note + two yes/no;
  Yes + held No -> warning, full Form 1116.
- Deducting: everything below hidden and cleared on save (normalize :711-715).

Field comparison: screen keys = mapper keys (taxpayer and `spouse*`), all read by compute; mismatches only in yaml (A13).

## C. Owner questions

| Q | IRS | TurboTax | H&R Block | Verdict / recommendation |
|---|---|---|---|---|
| C1 Default to credit, and to the no-Form-1116 election when the conditions are met, with a "change" link? | Credit vs deduction is the filer's choice (i1116 "Credit or Deduction"); the election is an election ("you may elect"), costs carryovers. | fdi484 "We see that you paid foreign taxes ... You may not have to complete the ... Worksheet ... if ... {MAXLIMIT} or less"; fdi494 asks "Do You Want the Deduction or the Credit?" | F1116KB: "If all of these apply, we have all the information we need for your foreign tax credit: ... held ... 16 days ... legally owed ... Yes (This is most common.) No" - no separate "claim without Form 1116?" question. | **Credit default: compute already does it** (unanswered = credit). **Election: IRS SILENT on defaults, competitors differ (HRB applies it after one yes/no, TT asks)** -> recommend HRB's way: one yes/no (held 16 days / legally owed), the election applied, "Use the full form anyway" link that also says carryovers are lost. OPEN only for the election default. |
| C2 Assume "paid"; accrual as a rare permanent choice? | i1116: cash-basis filers credit when paid unless they elect accrual; "Once you choose to do this, you must credit foreign taxes in the year they accrue on all future returns". | fdi531 "Usually the answer is 'Paid'" and "Your {year} return shows that your foreign taxes were paid" (carried from last year). | not found as a question | **IRS SILENT, competitors lean "paid" (TT says so)** -> assume paid, accrual under "Less common", last year's choice carried (compute already binds it: `Form1116AccrualElection.chosenHere`). |
| C3 One plain question for 16 days + legally owed? | Both are conditions of the election (i1116 / i1040 Sch 3 line 1). | not found | HRB folds all into one yes/no "(This is most common.)" | **COMPETITOR (HRB) does exactly this; IRS lists conditions only** -> one question, the full list in help. Today the app already asks one combined question (:167-168) - just reword. |
| C4 Hide the sidebar item when no statement shows foreign tax? | n/a | TT enters the topic only from "We see that you paid foreign taxes" or the deductions list | HRB: under credits list | **OPEN** -> keep it in the "less common" list (S37 situation `worked-abroad` already lists it, `screen-relevance.ts:125`), show it when a statement has foreign tax. Sidebar change - needs owner. |

## D. Build list

| Item | Decision |
|---|---|
| Opening: statement total line "Foreign tax counted so far: $X"; with nothing on file one question "Did you pay income tax to another country that is not on a statement?" | DO (S5, S13) |
| Credit / deduction as a stated default with "Deduct it instead (only helps if you itemize)" (A1, A6) | DO (compute default already) |
| Simple case: verdict + one yes/no (C1/C3) | DO after owner OK on the election default |
| Spouse joint note one sentence with the name (A5) | DO |
| AMT section only when the last computed return has AMT and an FTC (A7) | DO |
| Accrual moved to "Less common", warning before the choice (A10, C2) | DO |
| Flatten Income > Country into one item card per country and kind of income; plain category choices mapped to IRS categories (page) | DO |
| One "kind of tax" + one currency box by basis (A11) | DO |
| 904(b)(6), PTEP, interest apportionment, asset basis, losses -> "Less common for this income"; basis boxes only with investment interest | DO |
| Empty-state statement list wording (A9) | DO |
| K-3 rows count as statements for the election (A8) | DO (check compute first) |
| Result line after compute (credit, carried to next year) | DO |
| CSS / yaml / comment drift (A12-A14) | DO |
| Sidebar hide (C4) | NEEDS OWNER |
| Standard: "verdict instead of questions", two-currency pair rule, permanent elections show consequence first | suggest |

Pinned today: e2e `foreign-tax-credit-screen.spec.ts`, `form1116-accrued-choice-binds-next-year.spec.ts`, `form1116-deduction-year-carryover.spec.ts`,
`exchange-asset-and-amt-ftc-carryover.spec.ts`, `at-risk-sale-loss-amt-ftc-medicare.spec.ts`, `batch-606-followups.spec.ts`, ... (29 files grep the
form id); Karma `form-foreign-tax-credit.component.spec.ts`.

## E. Not verified
Nothing run. Compute paths for typed K-3 vs election (A8) and the joint-return accrual rule not traced to the end. Help file read by grep only.
