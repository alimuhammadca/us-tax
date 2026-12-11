# Select statements

- Tab: taxpayer | Section: Get started | Form id: `statements-select`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-statements-select.component.ts:11 (shell.component.ts:508, sidebar item :1527)`
- Spouse copy: `statements-select (same id; personKind='spouse'; dependents get a reduced list under Statements: screens/dependent/dependent__statements-select.default.png)` - Spouse sees the same 51 forms. On a dependent tab the picker lives in the Statements section instead of Get started, offers only the forms a dependent can have, and has no Prev/Next bar. Selection is one shared list: a form ticked on one tab is ticked for all (entries are split by SSN). From code; dependent capture exists but belongs to the dependent batch.
- Purpose: Pick which tax documents you received (W-2, 1099s, 1098s and so on) so they appear in your list of documents to enter.
- Who needs it: Everyone has at least one document - common. But most people have 1-5 of the 51 listed.
- Proposed name: **Your tax documents** - The papers you received for 2026 - tick them, or drop the files and we sort them.
- Placement: merge with tax-scenarios-select (as its 'Documents you will need' result) and with the checklist's 'Statements to enter' group; keep a manual 'Add another document' list reachable from the Statements section

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Calm grid, first choice inside the first window (374 px). But three columns over the full card, uneven rows, and selected state shown by a faint blue fill plus a green outline only on the last-clicked card. |
| language | 1 | Entirely form numbers and official IRS titles: 'Form 1099-PATR - Taxable Distributions Received From Cooperatives', 'Form 3922 - Transfer of Stock Acquired Through an Employee Stock Purchase Plan Under Section 423(c)'. The owner's brief says users will not remember form numbers. The word 'statement' itself is app jargon. |
| sections | 2 | Five groups, but the biggest everyday documents (mortgage, tuition, student loan, health insurance) are in 'Other', and territory W-2s sit in the first row beside the ordinary W-2. |
| flow | 2 | Comes straight after the situations screen that already added the needed documents, so the user is asked to confirm in form numbers what they just said in plain words. Nothing shows which cards were added by a situation. |
| speed | 2 | For the typical user everything needed is already ticked - the page costs 2.5 screens of reading for zero input. For a user who skipped scenarios it is 51 codes to decode. |
| relevance | 2 | All 51 shown to everyone, including Guam/USVI/Samoa/Puerto Rico wage forms, 1099-CAP, 1099-LS, 1099-SB, 1097-BTC, 1098-Q (documented as out of scope for the return). |
| consistency | 3 | Same card pattern as the scenarios page (good). Private styles; 16 px native checkboxes; destructive untick with a confirm that fires even when nothing was entered. |

## Today

Step 4 of Get started. Title 'Select statements' and a grey note ('Choose which statement forms you want to work with. Only selected forms appear in the Statements list.'). Then 51 checkbox cards in three columns under five group headings (Employment & compensation 10, Investment & capital 13, Pass-through, estate & trust 4, Retirement & government benefits 12, Other 12). Each card is the IRS form number in bold ('Form 1099-OID') and the official IRS title in 12 px grey ('Original Issue Discount'). Form W-2 is ticked by default. 2,026 px tall (2.5 screens). No search, no upload, no explanation of what any form looks like or who sends it. Unticking asks 'Remove Form W-2? This will delete its saved entries and cannot be undone.'

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Employment & compensation | always | 10 | Includes W-2GU, W-2VI, W-2AS, 499R-2/W-2PR next to W-2; W-2G (gambling) filed under employment. |
| Investment & capital | always | 13 | Includes Form 5498 (IRA contributions), 1099-LS, 1099-SB, 1097-BTC. |
| Pass-through, estate & trust | always | 4 | Three K-1s and Form 2439. |
| Retirement & government benefits | always | 12 | 1099-R, SSA-1099, RRB forms, HSA/ABLE/education forms. |
| Other | always | 12 | Mortgage (1098), tuition (1098-T), student loan (1098-E), health coverage (1095-A/B/C) sit in 'Other'. |

Counts: sections 5, questions default 51, questions all open 51, help icons 0, notes 52, words all open 480, height default px 2026, height expanded px 2026, first question y px 311

## Findings

- **[High / language / effort M]** Cards are IRS form numbers with official titles: 'Form 1099-G - Certain Government Payments', 'Form 1099-K - Payment Card and Third Party Network Transactions', 'Form 5498-SA - HSA, Archer MSA, or Medicare Advantage MSA Information'. Nothing says who sends it or what it is for.
  - Evidence: tiles/forms/start_personal/statements-select.default.t1.png
  - Recommendation: Lead with what the paper is and who sends it ('Wages from your employer'), form number second and muted ('Form W-2'). Add a one-line 'comes from...' and a thumbnail or 'what does it look like?' help. (S14, S20, S21)
- **[High / flow / effort M]** The page duplicates the previous step: ticking situations already pre-selects these documents, yet nothing here marks which ones came from the situations or why. A user who ticked 'I received unemployment benefits' sees 'Form 1099-G - Certain Government Payments' ticked without the connection.
  - Evidence: form-tax-scenarios-select.component.ts:218-222; checklist shows 'For: I received unemployment benefits' but this page does not
  - Recommendation: Merge into the situations result: show 'Documents you will need' (ticked, with the reason) and a closed 'Add another document' list for anything else. (S5, S8)
- **[High / relevance / effort S]** 51 forms for everyone, including four territory wage forms, 1099-CAP, 1099-LS, 1099-SB, 1097-BTC, 2439, 1042-S and 1098-Q (a contract-status form the project lists as out of scope for the return).
  - Evidence: tiles t1-t2; CLAUDE.md 'Out of Scope: Form 1098-Q'
  - Recommendation: Show about 12 common documents first; the rest behind 'Other / less common documents' with a search box. Territory wage forms appear only when the address or a situation says so. (S6, S7, S11)
- **[High / speed / effort L]** The only way to add a document is to find its number in this list, then go to the Statements section, open it and type or upload. There is no 'upload my documents and let the app work out what they are' on this page, although statement screens can read uploaded files.
  - Evidence: component template has only checkboxes
  - Recommendation: Put a drop zone at the top: 'Drop all your tax documents here' - the app recognises each type, adds it and opens it for checking. The list becomes the manual fallback. (S26)
- **[Medium / defect / effort S]** Unticking any card always opens 'Remove statement - Remove Form 1099-INT? This will delete its saved entries and cannot be undone.' even when the form was ticked a second ago and has no entries.
  - Evidence: form-statements-select.component.ts:130-145 (no check for existing entries)
  - Recommendation: Confirm only when entries with data exist, and say how many ('This deletes 2 saved Form W-2s'). (S24)
- **[Medium / sections / effort S]** Group names and membership do not match how people think: mortgage interest, tuition, student-loan interest and health-insurance forms are in 'Other'; gambling winnings (W-2G) is under 'Employment & compensation'; IRA contribution info (5498) under 'Investment & capital'; HSA and education-savings forms under 'Retirement & government benefits'.
  - Evidence: tiles t1-t2
  - Recommendation: Regroup by life area, matching the situations screen: Work / Bank and investments / Retirement and benefits / Home / Education / Health / Business and partnerships / Other. (S10, S11)
- **[Medium / language / effort S]** Page note is about the app, not the user: 'Choose which statement forms you want to work with. Only selected forms appear in the Statements list.' 'Statement' is used for documents the user calls 'my W-2' or 'my tax forms'.
  - Evidence: component line 18
  - Recommendation: 'Tick the tax documents you received for 2026. Not sure? You can add more later.' Use 'documents' (or 'tax documents') as the plain word everywhere. (S20, S21)
- **[Low / layout / effort S]** Selected cards get a pale blue fill (#EEF4FF) with no border; the just-clicked card also shows a green focus ring, so one ticked card looks different from the others. No count of how many are ticked, no 'only show ticked' view.
  - Evidence: tile t1 (Form W-2 card with green outline)
  - Recommendation: One selected style (border + fill + tick); a summary line 'You have ticked 3 documents' that stays visible. (S13, S16)
- **[Medium / flow / effort S]** No search on a 51-item list (the scenarios page has one). A user holding a paper marked '1099-NEC' must scan five groups.
  - Evidence: screenshot
  - Recommendation: Add 'Type the form number printed on your document' search at the top of the 'other documents' list. (S26)
- **[Low / consistency / effort M]** Shared selection across person tabs: a form ticked on the family-head tab is ticked on the spouse tab; the dependent's picker is in a different sidebar section (Statements) with no step bar. The sidebar repeats each statement title twice ('Form W-2 - Wage and Tax Statement' and under it 'Wage and Tax Statement').
  - Evidence: screens/get-started/statements-select.default.png sidebar; shell.component.ts:1425
  - Recommendation: Choose documents per household and assign each entry to a person when it is entered; one place for the picker on every tab. (S8)
- **[Low / accessibility / effort S]** Official titles are #7B8087 at 12 px (about 4.0:1). Group headings are divs, not headings. Checkbox is 16 px (the whole card is the label - good).
  - Evidence: component styles lines 59-68, 100
  - Recommendation: 14 px / 4.5:1 for the second line; real headings for groups. (S22)
- **[Low / other / effort S]** Missing: what to do when a document has not arrived or is wrong (the app has Form 4852 for a missing W-2 / 1099-R, hidden in Applications), and documents that are not IRS forms (property tax bill, charity receipts, childcare provider details).
  - Evidence: sidebar 'Missing or wrong W-2 or 1099-R (Form 4852)' under Applications
  - Recommendation: Add a line 'Missing a W-2 or 1099-R?' linking to that screen, and a short 'other papers to have ready' list driven by the situations ticked. (S21)

## Proposed form

1. **Add your documents** - shown when: always
   - Drop your tax documents here (PDFs or photos), or tick them below
   - _Each recognised file is added to the right type and listed with its sender ('Form W-2 - Acme Corp') ready to check._
2. **Documents you will need** - shown when: situations were ticked or statements exist
   - (ticked) Wages from an employer (Form W-2) - because: you had a job
   - (ticked) Sales of shares or funds (Form 1099-B) - because: you sold stocks
   - _Read-mostly list with status (0 entered / 1 entered) and an 'Enter' button, i.e. the same rows the checklist shows. Each can be unticked if not received._
3. **Common documents** - shown when: always
   - Wages (W-2)
   - Bank interest (1099-INT)
   - Dividends (1099-DIV)
   - Shares or funds sold (1099-B)
   - Unemployment or state refund (1099-G)
   - Freelance pay (1099-NEC)
   - Retirement withdrawals (1099-R)
   - Social Security (SSA-1099)
   - Mortgage interest (1098)
   - Tuition (1098-T)
   - Student loan interest (1098-E)
   - Marketplace health insurance (1095-A)
   - _One column or two at most; plain name first._
4. **Other / less common documents** - shown when: closed disclosure with a search box
   - Type the form number printed on your document, e.g. 1099-K
   - _The remaining ~39 forms grouped by life area. Territory wage forms only when relevant._
5. **Missing something?** - shown when: always, one line
   - A W-2 or 1099-R never arrived or is wrong - what to do
   - _Links to the Form 4852 screen._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Select statements | Your tax documents | 'Statements' is app vocabulary; users say tax documents or forms. |
| Choose which statement forms you want to work with. Only selected forms appear in the Statements list. | Tick the tax documents you received for 2026. You can add more later. | Speaks about the user's papers. |
| Form W-2 - Wage and Tax Statement | Wages from an employer (Form W-2) | Plain first, number second. |
| Form 1099-INT - Interest Income | Bank or savings interest (Form 1099-INT) | Names the sender. |
| Form 1099-G - Certain Government Payments | Unemployment pay or a state tax refund (Form 1099-G) | Says what it usually is. |
| Form 1099-NEC - Nonemployee Compensation | Freelance or contract pay (Form 1099-NEC) | Plain. |
| Form 1099-R - Distributions from Pensions, Annuities, Retirement | Money taken from a pension, IRA or 401(k) (Form 1099-R) | Plain. |
| Form 1098 - Mortgage Interest Statement | Mortgage interest from your lender (Form 1098) | Plain. |
| Form 1095-A - Health Insurance Marketplace Statement | Marketplace health insurance (Form 1095-A) | Plain. |
| Form 1099-K - Payment Card and Third Party Network Transactions | Payments through apps or cards such as PayPal, Venmo, Etsy (Form 1099-K) | Examples make it recognisable. |
| Schedule K-1 (Form 1065) - Partner's Share of Income, Deductions, Credits, etc. | Share of a partnership's income (Schedule K-1, Form 1065) | Plain. |
| Pass-through, estate & trust | Partnerships, S corporations, estates and trusts | 'Pass-through' is jargon. |
| Remove Form W-2? This will delete its saved entries and cannot be undone. | Delete your 2 saved Form W-2s? You can't undo this. | States the real loss; shown only when there is one. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Choose which statement forms you want to work with. Only selected forms appear in the Statements list. | shorten | Tick the tax documents you received for 2026. You can add more later. |
| Official IRS titles under each form number (51 of them), e.g. 'Transfer of Stock Acquired Through an Employee Stock Purchase Plan Under Section 423(c)' | move to help | Plain name first; official title available in the 'what is this?' help with who sends it, when it arrives (usually by January 31) and what if you don't have it. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| W-2GU, W-2VI, W-2AS, 499R-2/W-2PR | Address is not in a territory and the 'lived or worked in Puerto Rico, Guam, the USVI or American Samoa' situation is not ticked | address-taxpayer state; tax scenarios (military-foreign category) |
| K-1s, 1099-PATR, 2439, 1099-CAP, 1099-LS, 1099-SB, 1097-BTC, 1042-S, 3921/3922 | Default - shown only under 'less common' or when a matching situation is ticked | catalog statementIds per scenario |
| Form 1098-Q | Always (not used on the return) | CLAUDE.md out-of-scope list |
| The whole step as a separate page | Situations were ticked: fold into the situations result / checklist | TaxScenarioService.selectedIds |
| Delete confirmation on untick | The form has no entries with data | StatementDataService.getEntrySummaries (hasData) |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Which documents do you have? | Select tax scenarios (adds them), Your checklist (lists them), upload gates inside income forms ('Have you uploaded your W-2?' style checks) | One documents list fed by situations; forms read it instead of asking |
| Did you have digital asset sales (1099-DA)? | Digital assets (Personal) | Digital assets question, pre-answered Yes when a 1099-DA is on file |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Ticked documents | Situations ticked on the previous step (already done silently) | Listed first with the reason |
| Likely documents | Payers on the uploaded 2025 return is not available from a 1040 alone; use lines with amounts (wages, interest, dividends, pensions, Social Security) | 'Last year you had: wages, interest - expect a W-2 and a 1099-INT' as suggestions |
| Document type | File upload recognition | Recognised type and sender shown for confirmation |

## Input speed

- Typical user: Employee with a W-2, a 1099-INT and a 1098 who ticked situations on the previous step
- Today: Reads 2.5 screens of form numbers to confirm 3 ticks already made; 0-3 clicks
- After: Sees a 3-row 'Documents you will need' list on the situations result; 0 clicks, or 1 drop of files
- Biggest saving: Folding this step into the situations result removes a whole page for most users; upload-and-sort removes the need to know form numbers at all.

## Quick wins

- Plain name first, form number second, on all 51 cards.
- Rename page and section: 'Your tax documents'.
- Confirm deletion only when entries exist, with the count.
- Show 'because: <situation>' on pre-ticked cards.
- Move rare forms behind 'Other / less common documents' with a search box.
- Regroup mortgage, tuition, student loan and health forms out of 'Other'.

## Bigger changes

- Upload-and-sort: drop all documents, the app works out the types.
- Merge the step into the situations result and the checklist.
- Relevance rules for territory and business documents.

## Questions for the owner

- Is 'statement' the word to keep, or may user text switch to 'tax document' (sidebar section name included)?
- Can multi-document upload with automatic type recognition be assumed for the redesign (the per-statement upload exists today)?
- Should Form 1098-Q be removed from the picker since it has no place on the return?

## Possible defects

- Untick always asks to delete entries even when there are none (component lines 130-145).
- A failed delete on untick only logs to the console and re-ticks the box - the user gets no message (lines 149-156).
- Form 1098-Q is offered although documented as out of scope.
- The sidebar shows each selected statement's title twice (label and description are the same text).

## Suggestions for the standard

- Add a naming rule for documents: plain description first, sender, then form number in muted text - used identically in the picker, the sidebar, the checklist and messages.
- Add a rule for pickers longer than about 12 items: common first, the rest behind a disclosure with search.
- Extend S24: a destructive confirmation states exactly what will be lost and is skipped when nothing would be lost.

## Tax wording to verify

- Plain names must not narrow a form's meaning: Form 1099-G also reports other government payments; Form 1099-R covers annuities, IRAs and more; keep the official title reachable in help.
- Form 1099-K plain wording must not imply all amounts are taxable income.

## Not checked

- The delete confirmation dialog was read from code; a generic statement-delete dialog capture exists in screens/shell but was not opened for this page.
- Dependent picker (dependent batch).
- Upload recognition capabilities of the backend.
- 1366 and 1920 widths (no captures for this page).
- first_question_y_px is measured from the top of the content area (below the 57 px top bar), like data/metrics; y values quoted in findings from screenshots include the top bar.

