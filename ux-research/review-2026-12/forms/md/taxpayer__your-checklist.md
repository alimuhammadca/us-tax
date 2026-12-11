# Your checklist

- Tab: taxpayer | Section: Get started | Form id: `your-checklist`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-your-checklist.component.ts:65 (shell.component.ts:509-511, sidebar item :1545; step bar components/get-started-steps.component.ts)`
- Spouse copy: `your-checklist (same id; personKind='spouse'; also on each dependent tab)` - Each tab shows only that person's Personal screens and statements; messages about another person get a button that switches tab ('In: Spouse > Identification'). On the spouse tab messages about the family head read 'In: Family Head > ...'. There is no household view: nobody sees one list for the whole return. From code, not seen.
- Purpose: One list of everything still to do before your return can be worked out: your details, your tax documents, the screens your situations need, and problems found so far.
- Who needs it: Everyone, all the time - this is the natural home page of the return. Common (all users).
- Proposed name: **Overview (first item, above all sections)** - Where your return stands and what is left to do.
- Placement: move out of Get started to the top of the navigation as the return's home ('Overview'); merge the Select statements listing into its documents group

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | The row pattern (icon, name, pill, button) is clear and the best list design in the app. But rows span the full 993 px with the name at the left edge and the button 900 px away; the page has no upper limit (4,595 px in the capture) and the most important group - problems to fix - is last. |
| language | 2 | Group titles are plain. Rows are not: form numbers with the IRS title twice, 'Not started' on a statement the user may never receive, and compute messages in preparer language ('Verify you applied the Publication 525 tax-benefit rule'). |
| sections | 3 | Four groups are logical. Missing groups: the other people on the return (spouse, each dependent) and the result/next step. 'Forms to fill in' mixes things to do with things only to look at. |
| flow | 2 | It is the last of five set-up steps and its Next button leads into the Personal screens in alphabetical order (Address first). It should be the hub the user returns to after every screen, but nothing returns them here. |
| speed | 3 | One click to each task is good. No 'continue where I left off' button; the first unfinished item is not highlighted; 51 statement rows must be scrolled past to reach forms and messages. |
| relevance | 2 | Lists every selected statement as a to-do even if the user never received it; requires two optional Personal questions; shows read-only return forms; shows only this tab's person. |
| consistency | 3 | Own pill and button styles, but consistent inside the page. Status words differ by group (Done / Incomplete / Not started; n entered; Started; Must fix / Note). Button words differ (Start, Finish, Review, Enter, View, Fix). |

## Today

Step 5 of Get started. Four groups, each a heading, a thin green progress bar and rows of 'name - status pill - button': 'Your information' (the six Personal screens, e.g. 'Identification Done [Review]', 'Filing status Not started [Start]'), 'Statements to enter' (every selected statement, 'Form W-2 - Wage and Tax Statement / Wage and Tax Statement  1 entered [Review]'), 'Forms to fill in' (screens the ticked situations point to, with 'For: I'm married' in blue, some rows only 'View'), and 'Messages from your return' (flags the next compute would raise, e.g. a five-line 'Schedule 1 line 1 (taxable state/local refunds) is non-zero. Verify you applied the Publication 525 tax-benefit rule...' tagged 'Note' with 'In: Other incomes'). With one statement it is 1,165 px; in the captured state with 51 statements selected it is 4,595 px (4,134-4,176 px after compute). After 'Compute return' the page looks the same: no result, no refund or amount owed, no 'ready to file'.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Your information | always | 6 | '2 of 6 complete'. Counts the optional Third party designee and Presidential election campaign as required to be complete. Order differs from the sidebar (alphabetical there). |
| Statements to enter | always (empty text + link when none) | 51 | One row per selected statement type, alphabetical by form number. Title printed twice per row. '1 of 51 entered' in the captured state. |
| Forms to fill in | tax scenarios ticked | 7 | Mixes input screens (Start/Review, 'Started' is the best status available) with read-only return forms ('View': Form 8958, Form 8949, Schedule D). 'Filing status' appears here and in 'Your information'. |
| Messages from your return | always | 1 | 'Must fix' first, then 'Note'. Text comes straight from the compute engine. 'No problems found so far.' when empty. |

Counts: sections 4, questions default 8, questions all open 65, help icons 0, notes 1, words all open 1100, height default px 1165, height expanded px 4595, first question y px 335

## Findings

- **[High / flow / effort M]** The checklist is step 5 of a set-up wizard and then scrolls out of the user's path: after it, Prev/Next walk the Personal screens, and no screen returns here. Yet it is the only place that shows what is left.
  - Evidence: screens/get-started/your-checklist.default.png (step pill 5); shell.component.ts:2764 navigation order; shell_journey SH-17
  - Recommendation: Make it the home of the return: the screen shown on every sign-in after set-up, with one primary button 'Continue: <next unfinished item>'. Every form's 'Save and continue' offers 'Back to my checklist'. (S4, S24)
- **[High / other / effort M]** After 'Compute return' the checklist is unchanged (the after-compute capture is identical apart from the row count): no refund or amount owed, no 'your return is ready', no next step such as review, print or file.
  - Evidence: screens/get-started/your-checklist.after-compute.png vs .with-4-scenarios.png; shell_journey SH-25
  - Recommendation: Add a top band that always states where the return stands: 'Not worked out yet' / 'Worked out on Dec 10: refund $1,240' / '2 things must be fixed first', with the next action as one button. (S13, S24)
- **[High / layout / effort M]** With many statements the page is 4,595 px (5.7 screens): 51 near-identical 'Not started [Enter]' rows sit between 'Your information' and the two groups that matter most ('Forms to fill in', 'Messages from your return' at the very bottom).
  - Evidence: tiles/forms/start_personal/your-checklist.with-4-scenarios.t1-t4.png; metrics your-checklist.default.w1366 height 4134
  - Recommendation: Order groups by urgency: Problems to fix first, then what is unfinished, then finished items collapsed to one line each ('Your details - done'). Show at most the unfinished rows; 'Show all 51' on demand. (S6, S11)
- **[Medium / language / effort S]** Statement rows print the title twice: 'Form 1099-B - Proceeds from Broker Transactions' and under it 'Proceeds from Broker Transactions'; K-1 rows run to 'Schedule K-1 (Form 1065) - Partner's Share of Income, Deductions, Credits, etc.' twice.
  - Evidence: tile t2; component lines 119-121 (label + description)
  - Recommendation: One line: plain name, form number muted. Use the second line for something useful: who it is for and how many are entered ('Acme Corp, City Bank'). (S14, S20)
- **[High / language / effort L]** Messages are engine text for preparers: 'Schedule 1 line 1 (taxable state/local refunds) is non-zero. Verify you applied the Publication 525 tax-benefit rule: if you did NOT itemize in 2025, the refund is non-taxable and Line 1 should be $0; if you itemized but elected sales tax instead of state income tax...' - 70 words, tagged 'Note', with a 'Review' button.
  - Evidence: screens/get-started/your-checklist.default.png (Messages from your return)
  - Recommendation: Each message as: what is wrong in one plain sentence, what to do, one button. Here: 'You entered a state tax refund. It only counts as income if you itemized deductions last year. - Check my answer'. Details go behind 'Why?'. (S20, S21, S23)
- **[Medium / relevance / effort S]** 'Your information 2 of 6 complete' counts 'Presidential election campaign' and 'Third party designee' as unfinished ('Not started'), although both are optional on Form 1040. 'Everything on your checklist is done' cannot appear until they are answered.
  - Evidence: utils/personal-requirements.ts:67-70; component allDone lines 284-289
  - Recommendation: Optional questions do not count toward completion. Fold them into one short 'Final questions' item that is done by default (answer No) and can be opened. (S7, S18)
- **[Medium / relevance / effort S]** Every selected statement is a to-do: 'Statements to enter 1 of 51 entered'. A statement added by a situation but never received (for example Form 1099-B when the broker sent nothing) keeps the checklist from ever being 'done', and the only way out is to untick it on another page (which asks to delete entries).
  - Evidence: component lines 242-250, 287
  - Recommendation: Let each row be dismissed here: 'I didn't get one'. Count only documents the user says they have. (S7, S24)
- **[Medium / sections / effort M]** 'Forms to fill in' mixes screens to complete with read-only return forms labelled 'View' ('Form 8958', 'Form 8949', 'Schedule D'), and repeats 'Filing status' which is already in 'Your information'. For an input screen the best status is 'Started' - the list cannot say a screen is finished.
  - Evidence: tiles/forms/start_personal/your-checklist.with-4-scenarios.t3.png
  - Recommendation: List only screens with something to answer, once each, with a real done state (required answers present). Return forms belong in a separate 'Your return' area after the return is worked out. (S7, S13)
- **[High / other / effort M]** The checklist is per person tab. On the family-head tab nothing shows that the spouse's identification is empty or that a dependent's date of birth is missing, unless a compute message happens to mention it. There is no row for 'Add your spouse' or 'Add your children' even when the married or children situations are ticked.
  - Evidence: component inputs personalForms / statements are this tab's only; shell.component.ts:509
  - Recommendation: One household checklist: a 'People on this return' group with a row per person (You, Spouse, each child) showing done / still needed, plus 'Add spouse' / 'Add a child or other dependent' rows when the user said they have them. (S8, S24)
- **[Medium / consistency / effort S]** Six button words (Start, Finish, Review, Enter, View, Fix) and seven status words (Done, Incomplete, Not started, n entered, Started, Must fix, Note). 'Not started' is amber - the same colour family as a warning - on rows that may simply not apply.
  - Evidence: component lines 100-101, 127-128, 152-154, 177-179; styles .status
  - Recommendation: Three states only: To do (neutral grey), In progress (amber), Done (green); problems are a separate red 'Fix this'. Two button words: 'Start' / 'Open'. (S20)
- **[Low / language / effort S]** 'Still needed' names fields differently from the screens: checklist says 'Foreign address?', 'Main home in the U.S.?', 'Married for the year', '$3 to the fund?', 'Digital asset question', 'Allow another person to discuss this return with the IRS'.
  - Evidence: utils/personal-requirements.ts:19-70; personal.md PE-36
  - Recommendation: Use the exact question text (or its short label) from the screen, and open the screen focused on that field. (S20, S23)
- **[Medium / flow / effort S]** Order of 'Your information' rows (Identification, Address, Filing status, Digital assets, Presidential election campaign, Third party designee) differs from the sidebar's alphabetical order (Address, Digital assets, Filing status, Identification...) and from the Next-button order.
  - Evidence: screenshot rows vs sidebar; shell.component.ts:1439 sortByLabel
  - Recommendation: One order everywhere, by logic not alphabet: who you are, who is in your household, where you live, final questions. (S11)
- **[Low / layout / effort S]** Rows are 993 px wide: label at x=409, status pill at x=1187-1264, button at x=1277-1365. At 1920 px the gap between a row's name and its button exceeds 1,000 px. The step bar plus page title push the first row to 395 px.
  - Evidence: metrics your-checklist.default.json; w1920 contentWidth 1537
  - Recommendation: Reading column of about 800 px; make the whole row the click target. (S2, S3)
- **[Low / accessibility / effort S]** Progress bars have role=progressbar with labels (good). Status is carried by colour plus text (good). 'For:' lines are blue non-links that look clickable; sub-lines are 12.5 px grey. The circle icons look like radio buttons.
  - Evidence: tile t3 ('For: I'm married' in blue)
  - Recommendation: Make 'For:' plain muted text or a real link back to the situation; use a non-radio icon for 'to do'. (S22)
- **[Medium / validation / effort S]** Problems are only discovered here or at compute; the list separates 'Must fix' from 'Note' but a Note with no decision to make cannot be dismissed, so it stays forever. When the check fails the text is 'We couldn't check your return right now. Try again later.' with no retry button.
  - Evidence: component lines 165-190
  - Recommendation: Let the user mark a note as read ('Got it'); add 'Check again'. Show the count of must-fix items next to the page title and in the top bar. (S23, S24)

## Proposed form

1. **Where your return stands** - shown when: always (top band)
   - (status) Not worked out yet - 5 things left / Worked out Dec 10: refund $1,240 / 2 things to fix before filing
   - (button) Continue: <next unfinished item>  |  Work out my return (when nothing blocks)
   - _S13. After the return is worked out, this band also carries Review, Print, Download all, File._
2. **Things to fix or check** - shown when: any message exists
   - (row) plain one-sentence problem - Fix this
   - (row) worth checking - Open / Got it
   - _First group, must-fix on top. Each row names the person when it is about the spouse or a child._
3. **People on this return** - shown when: always
   - You: <name> - details, address (done / still needed: date of birth)
   - Your spouse: <name> - (done / still needed) or 'Add your spouse' when married
   - Each child or dependent: <name> - (done / still needed) or 'Add a child or other dependent'
   - Marital and filing status - (done / to do)
   - _One household list instead of one per tab. Rows are the entry points for adding a spouse or a dependent._
4. **Tax documents** - shown when: always
   - (row per document type the user has) Wages - Form W-2: 1 added (Acme Corp) - Open / Add another
   - (row) Sales of shares - Form 1099-B: not added yet - Add / I didn't get one
   - Add another document
   - _Only documents expected from the situations or already added. No rows for the other 40 types._
5. **Questions to answer** - shown when: situations ticked
   - (row per input screen needed) Childcare costs - to do - Start (because you paid for childcare)
   - ...
   - _Each screen once; real done state; no read-only return forms._
6. **Done** - shown when: items are finished
   - (collapsed) 7 finished items - Show
   - _Finished rows collapse so the page stays about one screen._
7. **Final questions** - shown when: always, counted as done by default
   - Crypto question, $3 campaign fund, someone the IRS may talk to - answered: No / No / No - Change
   - _The three one-question Personal screens folded into one row._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Your checklist | Your return - what's left | Says it is the overview, not a set-up step. |
| Everything your return needs so far, from your information, tax scenarios and statements. Work through it in any order; it updates as you go. | Everything still to do. Do it in any order - this list keeps itself up to date. | Shorter; no app nouns. |
| Your information | About you and your household | Covers spouse and dependents too. |
| Statements to enter | Tax documents to add | 'Statements' is app vocabulary. |
| Forms to fill in | Questions to answer | They are screens of questions, not forms. |
| Messages from your return | Things to fix or check | Says what the user must do. |
| Not started (on a statement) | Not added yet | Neutral; pairs with 'I didn't get one'. |
| Must fix / Note | Fix before filing / Worth checking | Plain consequence. |
| For: I sold stocks, bonds, ETFs or mutual funds | Because you sold stocks, bonds, ETFs or mutual funds | 'For:' reads oddly. |
| In: Other incomes | On the screen 'Other income' | Clearer pointer. |
| No tax scenarios selected yet. Select tax scenarios | You haven't told us what happened in 2026 yet. Tell us now | Plain. |
| Everything on your checklist is done. You can compute your return. | Everything is filled in. Work out my return | No 'compute'; make it a button. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Everything your return needs so far, from your information, tax scenarios and statements. Work through it in any order; it updates as you go. | shorten | Everything still to do. Do it in any order - this list keeps itself up to date. |
| Schedule 1 line 1 (taxable state/local refunds) is non-zero. Verify you applied the Publication 525 tax-benefit rule: if you did NOT itemize in 2025, the refund is non-taxable and Line 1 should be $0; if you itemized but elected sales tax instead of state income tax, the refund is non-taxable; if your 2025 SALT deduction was limited... | shorten | You entered a state or local tax refund as income. It is taxable only if you itemized deductions on your 2025 return and deducted state income tax. Check that answer. (Details: Why?) |
| We couldn't check your return right now. Try again later. | keep | We couldn't check your return just now. [Check again] |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Statement rows | The document type was never expected (no situation needs it) and has no entries | TaxScenarioService + statement entry summaries |
| Statement row counted as to-do | User pressed 'I didn't get one' | New per-document answer stored with the selection |
| Read-only return forms ('View' rows) | Always in the to-do list; show under 'Your return' once worked out | formRows kind === 'view' (tax-return-* ids) |
| Presidential election campaign / Third party designee as incomplete | Always - optional on Form 1040 | utils/personal-requirements.ts rules |
| 'Filing status' in Forms to fill in | It is already listed under people/household | personalRows contains the same id |
| Spouse rows | Not married | filing-status form; spouse tab |
| Finished rows | Collapsed once done | row status |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Which screens/documents apply (implicitly) | Select tax scenarios, Select statements, each form's first gate | Situations screen; the checklist only reflects it |
| Problems with the return | Compute dialog (scenario warnings), Messages bell in the top bar, banners on forms | This page is the single list; the others link to it |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Row status for personal details | Saved Personal forms (already done) | Done / still needed: <exact field labels> |
| Sender names under each document row | Statement entries (employer / payer name) | '1 added: Acme Corp' |
| Return result | Last computed return (refund / amount owed, date) | Top band |
| People rows | Spouse profile and dependents list | One row per person with their first name |

## Input speed

- Typical user: Married couple, two children, 3 documents, mid-way through
- Today: Scrolls 1.4-5 screens to find the next thing; must switch tabs to see the spouse's and each child's list; 2-4 clicks to resume (estimate)
- After: One screen; 1 click on 'Continue: <next item>'
- Biggest saving: A single household list with a 'Continue' button, problems first, finished items collapsed.

## Quick wins

- Put 'Messages from your return' first and 'Forms to fill in' second.
- Print each statement title once.
- Do not count the two optional Personal questions as incomplete.
- Add 'I didn't get one' to statement rows.
- Remove 'View' rows and the duplicate 'Filing status' row.
- Same order of Personal rows as the sidebar and Next button.
- Add a 'Check again' button and a 'Continue' button at the top.

## Bigger changes

- Make this the home page with a status band (result, next step).
- Household checklist with a row per person, including adding spouse and dependents.
- Plain-language rewrite of every compute message with a 'Why?' detail.
- Collapse finished items; show only expected documents.

## Questions for the owner

- Should this page become the landing page after sign-in (instead of the last page visited)?
- One checklist for the household, or keep one per person tab?
- May optional Form 1040 questions (campaign fund, designee) default to No and count as done?
- Who rewrites the compute messages in plain words - is a second 'plain' text per flag acceptable?

## Possible defects

- 'allDone' requires every selected statement to have an entry and both optional Personal questions answered, so 'Everything on your checklist is done' is unreachable for many correct returns.
- After compute nothing on the page changes except counts (no result shown).
- A note-level message can never be cleared by the user.
- 'Forms to fill in' counter says '1 of 4 started' while 7 rows are listed (3 are View rows) - reads as a mismatch.
- The situation 'I support a parent, older child or other relative' produces only the row 'Child Tax Credit settings' and no 'add a dependent' row (the 'dependent' form id has no label on this tab and is dropped).

## Suggestions for the standard

- Add a rule for the overview page: status band, problems first, one Continue button, finished items collapsed, one household list.
- Add a status vocabulary to S20: To do / In progress / Done / Fix this - one colour each, used on every list.
- Add a rule: optional questions never block 'done'.
- Add a rule for engine messages: one plain sentence + action + optional 'Why?'; no form line references in the first sentence.

## Tax wording to verify

- Plain rewrites of compute messages must keep the condition exact (e.g. state refund taxable only to the extent the deduction gave a tax benefit - sales-tax election and the SALT limit both matter); keep the full rule under 'Why?'.
- Defaulting the designee and campaign-fund answers to No matches an unchecked box on Form 1040, but the digital-asset question must be answered Yes or No by every filer - it cannot default.
- 'I didn't get one' must not hide income: wages or interest are taxable even without a form; say so on that action.

## Not checked

- Spouse and dependent tab versions: from code, not seen.
- A state with a 'Must fix' message, the 'all done' banner, and the error state: from code, not seen.
- The captured 51-statement state is a capture set-up (all statements selected), not a typical user state; heights for it are worst case.
- Word count is an estimate from measured characters.
- first_question_y_px is measured from the top of the content area (below the 57 px top bar), like data/metrics; y values quoted in findings from screenshots include the top bar.

