# Batch notes: "Applications" (9 input forms, family-head tab) - 2026-12-11

Analysis only. Per-form files: `forms/json/taxpayer__<form_id>.json` for `ctc-actc-screening-taxpayer`, `form8862`,
`estimated-tax-payments-taxpayer`, `extension-of-time-taxpayer`, `form-8938`, `form-8379`, `form4852-taxpayer`,
`31-other-payments`, `refund-and-amount-owed-taxpayer`. Screenshot tiles: `tiles/forms/applications/`.

## 1. Scores (1 poor - 5 good, against `_standard.md`)

| Form | Layout | Language | Sections | Flow | Speed | Relevance | Consistency | Total /35 |
|---|---|---|---|---|---|---|---|---|
| Refund and amount owed | 2 | 1 | 2 | 1 | 2 | 1 | 2 | 11 |
| Other payments / credits | 2 | 1 | 2 | 2 | 3 | 1 | 3 | 14 |
| Foreign assets (Form 8938) | 2 | 2 | 3 | 2 | 1 | 2 | 3 | 15 |
| Missing or wrong W-2 or 1099-R (Form 4852) | 3 | 2 | 3 | 2 | 2 | 2 | 2 | 16 |
| Child Tax Credit settings | 3 | 2 | 2 | 3 | 3 | 1 | 3 | 17 |
| Extension of time | 3 | 2 | 2 | 2 | 2 | 3 | 3 | 17 |
| Credits after disallowance | 3 | 2 | 3 | 2 | 4 | 1 | 3 | 18 |
| Injured spouse (Form 8379) | 3 | 2 | 3 | 3 | 3 | 1 | 3 | 18 |
| Estimated tax payments | 2 | 3 | 3 | 3 | 3 | 2 | 3 | 19 |

The most important screen in the group (where the refund goes) scores lowest. Relevance is the weakest column: 5 of 9
forms score 1.

## 2. The section itself

### What "Applications" is today
`shell.component.ts:1451` builds a sidebar section "Applications" (pen-on-page icon) from `applicationItems`
(`:1134-1162`), sorted A-Z. It sits between Deductions and Tax Return, collapsed by default (`:910-914`). The top bar
prints "Applications" as the largest text on every one of these screens. The dependent tab has one item (Estimated tax
payments).

### Why the name fails
- To a non-tax person "Applications" means apps or job applications. Nobody looking for "where do I put my bank account
  for the refund" will open it. (Already raised: `findings/visual_shell.md` VS-36, `findings/language.md:675`.)
- Only two of the nine screens are applications in any sense (asking the IRS for more time; asking for a share of a
  joint refund back). The other seven are payments, a result, a substitute document, a foreign-asset list and two
  credit follow-ups.
- A-Z order puts "Child Tax Credit settings" first and "Refund and amount owed" last.

### The nine screens are five different kinds of thing

| Kind | Screens | Where it belongs |
|---|---|---|
| Money already paid / the result | Estimated tax payments, Extension of time (the payment), Other payments / credits, Refund and amount owed | A final group **"Payments and refund"**, in the order: tax already paid -> extension -> your refund or payment |
| A request to the IRS | Extension of time (when still to be requested), Injured spouse | Finishing / filing steps; Injured spouse reached from the refund step on joint returns only |
| A substitute statement | Missing or wrong W-2 or 1099-R | **Statements** - offered where W-2s and 1099-Rs are added |
| Credit follow-ups | Child Tax Credit settings, Credits after disallowance | **Credits** (Deductions and credits), merged into one screen "Credit denied in an earlier year", listed only when it applies |
| Foreign reporting | Foreign assets (Form 8938) | A **Foreign** group with Foreign income, Foreign tax credit, Tax treaty positions |

### Proposed end state
- The section name "Applications" disappears.
- New last-but-one group **"Payments and refund"** (before Tax Return), in flow order, not A-Z:
  1. Tax you already paid (estimated payments) - listed only when likely.
  2. More time to file (extension) - listed only when the user says so.
  3. Your refund or payment - always; bank account first; penalty details only when they apply.
- Everything else moves to its topic or is listed only when its precondition holds. For an ordinary wage earner the
  group shows exactly one screen.

| Today | Proposed name | Proposed home | Listed when |
|---|---|---|---|
| Refund and amount owed | Your refund or payment | Payments and refund | always |
| Estimated tax payments | Tax you already paid (estimated payments) | Payments and refund | scenario tick, last year's line 36 / estimated payments, or business / rental / K-1 income |
| Extension of time | More time to file (extension) | Payments and refund | scenario tick or saved answer |
| Other payments / credits | (dissolved) Unusual payments | Form 2350 -> extension screen; section 965 -> Other tax items; write-ins -> "less common" | saved amount only |
| Injured spouse (Form 8379) | Protect your share of a joint refund | From the refund step | joint return + user says a debt exists |
| Missing or wrong W-2 or 1099-R (Form 4852) | My W-2 or 1099-R is missing or wrong | Statements | user picks it when adding statements |
| Child Tax Credit settings + Credits after disallowance | Credit denied in an earlier year | Credits | a child credit, EIC or AOTC is claimed and the user reports a denial |
| Foreign assets (Form 8938) | Foreign accounts and investments | Foreign group | something foreign on the return or scenario tick |

## 3. Cross-form patterns

1. **Dead-end screens with Save.** Four of nine captured screens have no field, or only "not for you" text, and still
   show Reset / Save / Clear: Credits after disallowance (3 status bullets), Injured spouse (1 amber sentence; title
   "Injured spouse (E2E and spouse)" with no spouse), Form 4852 (advice only until Add), Child Tax Credit settings for
   a filer with no children ("No child qualifies ..." then a question). Other payments has 3 status boxes out of 6.
   On the spouse tab, joint returns add five more one-sentence pages (CTC, 8862, Refund, Extension is a 2-field page,
   Other payments a note).
2. **Status boxes that report another screen.** "None on the last computed return. It is figured on <link>." (x3 on
   Other payments), "Not answered yet - ... is asked on <link>" (CTC, Puerto Rico), "<credit>: not disallowed ...
   (<link>)" (x3 on 8862), "Lines 1-3 ... come from Identification and Address" (4852). Each is a bordered card.
   They show the app knows the answer; the standard says say nothing or one line (S7).
3. **Form addresses in titles and labels.** Counted in section titles alone: "(line 2)", "(Part II)", "(Part III)",
   "(Part IV)" (8862); "(line 10)", "(line 12)", "(line 13b)", "(line 13c)", "(line 13d)", "(line 13z)" (Other
   payments); "(Schedule 3-A)", "(lines 35b-35d)", "(line 36)", "(Form 8888)", "(line 38)", "(Form 2210)",
   "(Form 2210 Part II)", "(Form 2210-F)" (Refund); "(Part IV)" (8938). Plus field labels "(line 4)" ... "(line 20)",
   "(7a; W-2 box 1)", "(box C, Schedule AI)".
4. **The same topic spread over several screens.**
   - Denied credit: 3 gate blocks (EIC, CTC, Education) + Credits after disallowance = 4 screens.
   - Extension payment: Form 4868 on Extension of time, Form 2350 on Other payments.
   - Underpayment penalty: dated payments and "When tax was withheld" on Estimated tax payments; last year's figures,
     waiver, annualized income and farming on Refund and amount owed.
   - Section 965: Other payments (installments), Refund (last year's 965 tax), Other tax items (965(i)).
   - Last year's return: Refund asks 2025 filing status, AGI, tax, credits and whether the user itemized; Estimated
     payments asks last year's line 36; the Last year 1040 upload already feeds both.
5. **"From the last computed return" as prose.** Refund ("you owe $38.00 (line 37)"), CTC ("line 19 ... $0, line 28
   ... $0"), Extension ("total tax (Form 1040 line 24a) $116.00 Use; payments ... $78.00 Use"), Other payments,
   Injured spouse ("Compute the return to see the joint amounts here."). Five wordings, all small grey text, some with
   "Use" links instead of filling the box. One result-line pattern is needed (S13), and values should be filled, not
   offered.
6. **Derived answers shown as silently pre-selected radios** (Refund: "full-year return" Yes, Schedule 2 / 3 No, a
   typed 0.00) versus derived answers with a note ("We answered Yes from Foreign income ... Check it." on 8938, "We
   answered Yes from your address in Texas" on 8379). The second is better; best is a fact line with "change".
7. **Repeat patterns differ.** Add: green underlined link "Add another payment" (Estimated), bordered buttons "Add an
   account" / "Add another foreign asset" (8938), "Add a Form 4852", "Add a write-in". Remove: red pill (Estimated,
   8938, 4852), grey pill (Other payments). Card titles: "Account 1", "Other asset 1", "Form 4852 1", "Write-in 1".
   Cards never collapse (8938: about 1,050 px per account). A card inside a box on Other payments and on the split
   refund.
8. **Three field skins on one screen.** Grey borderless 41 px boxes (text, money), white bordered 39 px selects
   (radius 6), white bordered 81 px text areas (4852), plus a native 13 px tick box (Refund) and PrimeNG tick boxes
   (8938, 8379). Date placeholder "YYYY-MM-DD" everywhere. Money left-aligned, no $.
9. **Sensitive numbers typed blind.** SSN (Estimated), employer number (4852 - not even secret), foreign account
   number (8938), routing and account number (Refund): password box after the first character, entered once.
10. **Help icons.** Not real buttons (an `<i role="button" tabindex="0">` with a click handler only, in all nine
    templates - from code, keyboard not tested). Repeated per field for the same text: 65 icons on Foreign assets
    with 2 accounts and 1 asset; 7 identical ones for the Part III amounts of each item.
11. **No Back / Next.** All nine end in Reset (left, bordered) and a pale Save (right). Each is a dead end; Save
    feedback appears at the top of pages up to 4,278 px tall.
12. **Good things worth keeping.** One opening question on Extension, Foreign assets and Injured spouse (S5); the
    threshold verdict on Foreign assets; "Use $X for all four periods" and the pre-filled last-year refund on
    Estimated payments; worked-out shares on Injured spouse; statements listed and auto-replaced on Form 4852;
    cross-form rules stated where they bite ("With Form 8379 the refund can't be split"); plain page title "Missing
    or wrong W-2 or 1099-R"; partial save with "Still to answer: ...".

## 4. Merge / split / move list

- **Merge:** Child Tax Credit settings + Credits after disallowance + the denial blocks on Earned income credit and
  Education credits -> one screen "Credit denied in an earlier year".
- **Merge:** Form 2350 payment (Other payments) into the extension screen.
- **Dissolve:** Other payments / credits (see table above).
- **Split:** Refund and amount owed -> (a) refund destination / how to pay, (b) penalty details shown only when they
  apply, (c) "Did you itemize in 2025?" moved to the state-refund entry or Last year's return.
- **Move:** "When tax was withheld" from Estimated tax payments to the penalty step.
- **Move:** Form 4852 to Statements; Foreign assets to a Foreign group; Injured spouse behind a question in the
  refund step.

## 5. Missing (owner asked for this)

1. **How to pay when you owe.** The refund screen says "you owe $38.00 (line 37), due April 15, 2027." and nothing
   else. No ways to pay, no "can't pay in full", no statement that paying is separate from filing.
2. **Bank account before compute.** Direct-deposit boxes exist only after a compute shows a refund.
3. **"I have no bank account"** and what the IRS does then (paper cheques are being phased out per
   `findings/filing_flow_and_missing.md`).
4. **A "what counts as paid so far" summary** - tax taken out of pay, estimated payments, extension payment,
   refundable credits - with links. Today only fragments exist as status sentences on Other payments.
5. **Next steps for things done outside the app** - the extension: deadline, IRS link, open the filled Form 4868,
   "I've done this". Today it is one amber sentence.
6. **FBAR reminder on the page** (it is only inside a help popup on Foreign assets).
7. **Carry-forward from last year** for repeat data: foreign accounts, bank account for the refund, section 965
   balance. Not seen in these screens (not searched in the backend).
8. **A filing-time checklist** to hold reminders that are now on input screens (write "Injured Spouse" on Form 1040;
   list line 13b income types).
9. **Entry point for a missing W-2 from the statements area.**

## 6. Suggestions for the standard

- S5/S7 addition: a form whose precondition fails (no dependent, not a joint return, no credit claimed) is **not
  listed**, rather than listed with a "not for you" message.
- New: **no Save / Reset / Clear on a page with no field**; no Clear on a single-question box (S10 covers the box).
- New: **status of another screen is a line, never a card**; a page may not consist only of such lines.
- New: **result line pattern** - one style, normal text size, for "what the app worked out" (refund, verdict "form
  not needed", credit amount), distinct from amber warnings and grey notes.
- S9 extension: values the app can compute are **filled in and marked with their source**, never offered as a "Use"
  link, and never as a silently pre-selected radio.
- S17 clarification: optional rare facts about a repeated item ("opened this year") may be tick boxes; real questions
  stay Yes/No.
- S12 addition: a **threshold pre-check** pattern ("do you need this form?") before a long repeated list; and a
  **split-between-two-people table** (joint / share / remainder).
- New: **things to do outside the app** get a next-steps panel (deadline, link, done tick), not a warning sentence.
- New: **sensitive numbers** - visible while typing, masked on leaving; bank account typed twice; never mask
  non-secret numbers (employer EIN).
- New: **one help icon per group** of same-kind fields.
- New: sidebar groups in **flow order**, not A-Z, at least for the final group.
- New: **no catch-all screens organised by form line** (Other payments / credits).

## 7. What I did not check

- No browser: everything is from source, the captured screenshots (sliced to `tiles/forms/applications/`) and
  `data/metrics/*.json`. Keyboard behaviour, focus order and the help popups were not exercised.
- The capture account is a single filer who owes $38 with no dependents, so these states were **not seen** and are
  analysed from code only: the refund path (direct deposit, split refund, apply to next year); all of Injured spouse
  past its dead-end message; Parts II-IV of Credits after disallowance; the W-2 / 1099-R amount grids of Form 4852
  (no type was picked in the "expanded" capture); foreign-currency fields and extra issuers on Foreign assets; the
  married-filing-separately "Paid jointly" box on Estimated payments; Form 2210 box E.
- Spouse-tab copies: read in code; the seven spouse screenshots were sliced but not opened.
- Help text files: read fully for Child Tax Credit settings; subtitles and a few entries only for the others.
- YAML intake specs in `C:/us-tax/yamls/` were listed but not read (the components are newer than the specs per
  their header comments).
- Backend use of fields (extension payment method / date, Form 4852 replacement matching, penalty at small balances)
  was not verified.
- `words_all_open` in every JSON is an estimate (rendered text characters / 6). Shares of filers ("1 in 8",
  "1 in 10") are my estimates, not app data.
- The dependent copy of Estimated tax payments belongs to another batch.
