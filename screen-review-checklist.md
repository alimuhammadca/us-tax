# Screen Review Checklist

The changes we make to a screen in the owner's screen-by-screen review, so the next screen gets the same treatment.
Apply every item to the screen **and** to each of its tabs (Family Head, spouse, dependent - one component often serves
more than one tab). The list grows as we learn: add a new item when a review produces a new kind of change, with the
screen it came from.

Started 2026-11-03. Related rules: `rules.md` ("No hard-coded tax year", "No formatting characters in the database").

---

## 1. Subtitle

- [ ] Plain words: say what the screen asks and why it matters to the user. No YAML, no internal names.
- [ ] No Form 1040 line numbers or other return mechanics ("help fill in lines 1a, 1b and 1g") - those go in the help.
- [ ] Worded for the tab: "you" / "your spouse" / the dependent's name.
- [ ] Year from `tax-year.ts`, not typed.

*From: Digital assets, Presidential election campaign, Employment.*

## 2. Help (the info icons)

- [ ] Rewritten from the IRS source, IRS rule first: `C:\us-tax\docs\books` (TY2025 editions `<name>--2025`), the form
      instructions, the publication (e.g. Pub. 926), or the 2025 prior edition from `irs.gov/pub/irs-prior/`. Never
      general web text.
- [ ] Sources listed in a comment at the top of the help file.
- [ ] Help lives in one shared file `src/app/data/<screen>-help.ts`, used by every tab's component - not a copy per
      component.
- [ ] Worded for the tab: "you" / "your spouse" / the dependent by name (e.g. `employmentHelpForDependent(name)`), plus
      any rule specific to that person (a dependent's wages go on the dependent's own return).
- [ ] Every question has a help icon; add one where it is missing (e.g. the chapter 11 question).
- [ ] Check the old text for wrong claims and fix them (e.g. "Schedule H rules" was really Pub. 926; inmate wages go
      to Schedule 1 line 8u, not line 1a; a frozen deposit is one held by a bankrupt or insolvent institution, not any
      court-frozen account; a section 1278(b) choice covers bonds acquired that year and later, not "once in a lifetime";
      a "this application does NOT compute" note about a tax the return does compute (Dividend income, Form 8960); a
      penalty amount from an older year ($310, not the 2025 $340); a rule stated backwards (surrogate foreign corporation); codes the IRS never gave as examples ("ABLE",
      "PYAB" for line 4c); threats the instructions don't make (a CP2000 notice and a 10% penalty for a rollover statement).
- [ ] Long help must scroll inside the modal (shared help-modal already does: max-height 90vh).
- [ ] Explanations go behind the help icon, not on the screen. An on-screen note is only for something the user must act on
      or should know about their own answers: a warning, a pointer with a link to the screen where something is entered, a
      note saying an answer was filled in. A paragraph explaining a rule under a question ("The Section 962 election is now
      supported. Enter your CFC inclusions ... consult a tax professional") is help: move it into the question's help and
      leave at most one line with the link (owner 2026-11-06, Other incomes).
- [ ] A note that names another screen uses the sidebar name and links to it (it said "Line 16 tax form"; the screen is
      Other tax items).

*From: Digital assets, Presidential election, Third party designee, Prior-year carryovers, Employment.*

## 3. Tax year

- [ ] No typed year in labels, help, hints or dates: `TAX_YEAR`, `PRIOR_TAX_YEAR`, `FILING_YEAR` from
      `src/app/tax-year.ts` (in templates expose a field, e.g. `readonly currentTaxYear = TAX_YEAR`).
- [ ] Dates derived from the year are computed (e.g. designee authorization ends April 15, `TAX_YEAR + 2`).
- [ ] Don't rely on reference data that can be null for a label (`taxYear` from `/api/reference-data`).
- [ ] Keep literal: saved field names, IRS form revision labels, comments.

*From: Identification, Digital assets, Third party designee, Employment.*

## 4. Number inputs (SSN, ITIN, PIN, ZIP, phone, dates)

- [ ] Digits only, formatted as typed: `appDigitFormat` (ssn | pin | designeePin | zip | phone, `[phoneInternational]`);
      dates use `<app-date-input>`.
- [ ] Same rules as Identification / Address for the same kind of field.
- [ ] Validation with a clear message (`utils/id-validation.ts`); a malformed value blocks the save with the field
      message.
- [ ] Digits only in the model and the database - no dashes, parentheses or spaces. Backend `InputNormalizer` strips
      them for the form id; output formats them (e.g. `InputNormalizer.formatPhone`).
- [ ] PINs masked with a show/hide eye (see item 14).

*From: Identification, Address, Third party designee.*

## 5. Form names

- [ ] Never a bare form number ("1099", "4852", "Schedule C") in user text - notes, labels, section titles, help,
      status messages, link text.
- [ ] First mention in each note / help popup gives the IRS title; later mentions in the same note may be short.
      Examples: Form W-2 (Wage and Tax Statement); Form W-2c (Corrected Wage and Tax Statement); Form 1099-NEC
      (Nonemployee Compensation); Form 1099-MISC (Miscellaneous Information); Form 4852 (Substitute for Form W-2);
      Form 8919 (Uncollected Social Security and Medicare Tax on Wages); Schedule C (Profit or Loss From Business);
      Form 1040 (U.S. Individual Income Tax Return); Schedule 1 (Additional Income and Adjustments to Income);
      Form 1040-X (Amended U.S. Individual Income Tax Return); Form SS-8 (Determination of Worker Status);
      Pub. 926 (Household Employer's Tax Guide).
- [ ] Use the sidebar's real screen names ("Uncollected Social Security", not "Uncollected wages").

*From: Employment.*

## 6. Links in notes

- [ ] A note that names another form links to it with `<form-link>` (`components/form-link.component.ts`) instead of
      "open X under the Y section of the sidebar".
- [ ] Person-aware target: the component's `linkTo(base)` returns the tab's own copy (`-taxpayer`, `-spouse`,
      `-dependent`), or `null` where that person has no such form - the name then shows in bold without a link.
- [ ] `[beforeOpen]="saveForLink"`: partial save of the screen (no validation) before leaving.
- [ ] Statement targets (`w-2`, ...) are selected if needed; `[entryId]` opens a specific entry (the W-2 to correct).
- [ ] The opened screen shows "Back to <screen>" (`returnLabel`).
- [ ] A list or summary that shows amounts taken from statements (e.g. "Form W-2, Acme Analytics Inc, Box 10: $1,500")
      links each row to that statement entry: `<form-link formId="w-2" [entryId]="row.entryId">`, so the user can open and
      check or correct the exact Form W-2 the amount came from. Keep the entry id when building the rows.
- [ ] A screen that lists or reads statements shows only the statements of the person whose screen it is (their SSN on
      the statement: Family Head, spouse or dependent). A statement without an SSN is listed nowhere; every statement
      screen saves it but shows an error dialog asking for the SSN (`StatementDataService.saveEntry` +
      `utils/statement-recipient.ts` STATEMENT_PERSON_TIN; not Form 1042-S, whose U.S. TIN is "if any"). Owner 2026-11-05.
- [ ] A statement with no SSN is matched by the name on it when it fits exactly one household person
      (`utils/person-name-match.ts`, backend `PersonNameMatch`), and the screen says "matched by name".
- [ ] Use the shared test, not a copy: `utils/statement-owner.ts` (`loadHouseholdPeople`, `statementOwnedBy`: SSN first,
      then the name). A comment that says a screen filters by SSN is not the filter - check the code (Interest income
      listed every person's Forms 1099 under a comment claiming a spouse-TIN filter).

*From: Employment (Form 4852, Business income, Uncollected Social Security, W-2); Child and dependent care (box 10 rows,
owner 2026-11-04).*

## 7. Wording and grammar per tab

- [ ] Each tab reads correctly: "Was your spouse", not "Were your spouse"; the dependent's name, not "you".
- [ ] Remove leftover tags or internal markers shown to users (e.g. "NOW SUPPORTED").
- [ ] No template code shown as text: in an inline template (inside backticks) an apostrophe in a quoted string needs
      `\\'` (e.g. `'your spouse\\'s'`), because `\'` reaches Angular as a bare `'` and the whole `{{ ... }}` prints
      as text. Look at every message that only shows for another person (spouse, dependent) - that is where it hides.
- [ ] Build "Were you" / "Was your spouse" from who the screen is about, not by patching a sentence: `.replace('Was you', 'Were you')` also
      turns "Was your spouse" into "Were your spouse" (HSA). The spouse e2e asserting the spouse's question caught it.
- [ ] A component shared by two tabs (Family Head and dependent): search its whole template for "you" / "your", not
      only the questions - picker warnings, hints, notes and caps warnings are easy to miss (Medicaid waiver second pass).

*From: Prior-year carryovers, Employment.*

## 8. Placement and per-person copies

- [ ] Is the screen in the right section and step of the workflow (e.g. Prior-year carryovers moved to Get started)?
- [ ] Does each spouse need their own copy (form ids `<base>-taxpayer` / `<base>-spouse`)? Household-only forms stay
      single.
- [ ] Layout matches the section's other screens (`form-card`, shared `<form-actions>` Prev / Save / Next bar).
- [ ] Title as on the other screens: `<h3>Screen name (person)</h3>` (`ownerNames.taxpayerLabel()` / `spouseLabel()`, or the
      dependent's name), then the statement badges ("Forms W-2 (Wage and Tax Statement) on file: 2"). No "Tax Year 2025"
      tag (the year is in the top bar and footer) and no "Form 8839" tag (the form is named in the subtitle or help).
- [ ] Gaps found but deferred go in `outstanding.md` (e.g. MFS spouse Last year 1040).

*From: Prior-year carryovers; Adoption expenses (title tags, owner 2026-11-04).*

## 9. Tax scenarios

- [ ] Each form on the screen that the calculation reads is linked to a matching scenario in `data/tax-scenarios.ts`;
      add a new scenario only with the owner's approval.

*From: Incomes forms audit (Other earned income, SE tax options, Form 8824, Form 4684, Lump-sum, dependent forms).*

## 10. Statement screens (W-2, 1099, ...) - different rule

- [ ] "Values yes, structure no": any visual or structural change needs the owner's confirmation.
- [ ] Compare the boxes against the IRS 2025 (or earlier) edition of the recipient copy (Copy B) - boxes only, not
      spacing; ignore 2026 editions.
- [ ] Labels must not be clipped (e.g. 1099-OID box 12 / 13); box numbering as on the form (1095-A lines 21-33).

*From: statement box audit (1095-A, 1099-OID, 1099-Q).*

## 11. Tests and records

- [ ] An e2e spec per reviewed screen covering each tab: subtitle text, key IRS phrases in the help, the year, links
      open the right copy and come back, values saved digits-only.
- [ ] Update existing specs that assert the old wording; run the related e2e (`--workers=1`, fresh `--output`).
- [ ] Before trusting an e2e run, check the UI dev build after the LAST edit is clean (no `X [ERROR]` after the last
      "Changes detected"): with a template error the dev server keeps serving the previous bundle, so the run passes on
      old code (Pension withdrawals: a broken heading passed 60 tests).
- [ ] A clean build is not proof either: the watcher can miss a file (a data file edited by a script was never rebuilt,
      and a later rebuild still served the old module). Compare the edited file's time with the last "Application bundle
      generation complete", and grep the served code for one new string (curl `localhost:4200/`, its `.js` files and the
      `chunk-*.js` they name); if it isn't there, restart `npm start` (Social security benefits: 4 tests failed on old help).
- [ ] A template list must not come from a getter that builds new arrays or objects on every call (`get questions() { return
      [...] }`): `*ngFor` then destroys and recreates every field on each check, the page never settles and every UI test
      times out with "Target page ... has been closed" and an empty result folder. Build the list once and keep it
      (Capital gain/loss, 2026-11-06).
- [ ] After a backend edit, wait for `/q/health/ready` before starting the run: a hot reload in the middle of a run fails
      its requests and looks like a flaky test.
- [ ] A rule the screen shows (a "Disqualifies" banner, an eligibility verdict) must be the calculation's rule: the screen said either of
      Form 4972 lines 3 and 4 disqualified, the calculation (and the form) said only both - every beneficiary saw "not eligible". Test
      the verdict in the e2e with one No and with both (Lump-sum distributions).
- [ ] Every key the calculation reads from the screen's form is either asked on the screen or sent back as loaded: a mapper that rebuilds
      every column from the payload erases a key the screen doesn't send (Other tax items erased Form 8978, section 965(i) and line 2b on
      every save). Compare the mapper's columns with the screen's payload.
- [ ] An amount another screen figures is not typed here too: typed and figured amounts were added (Form 8611, 8828) or the typed one
      replaced the figured one for both spouses (HSA / MSA). Link to the screen that figures it instead (Other tax items).
- [ ] A question the screen asks must be saved. An answer kept only in the component (a wizard's routing answer) comes
      back blank on reopening; it needs a column (field addition: owner's sign-off).
- [ ] A "no such word" check uses a whole-word pattern: `not.toContainText(' you ')` trims the text to "you", which then matches "your
      spouse" (Business casualties and thefts). Write `not.toContainText(/\byou\b/)`. A file path in a spec is a Windows path
      (`C:/Users/...`): a Git Bash path (`/c/Users/...`) makes Node write under `C:\c\`.
- [ ] A per-item limit on the form is applied per item, not to the total: Schedule H line 1 takes "only the first $176,100 of that
      employee's cash wages" - the calculation added every employee's full wages (Household employees). Read each line's instruction
      for "each", "per" and "that employee's".
- [ ] A question whose answer the IRS publishes (is this a credit reduction state?) is worked out from what the user already picked (the
      state), not asked - and the figure it changes is computed, not left as an "understated" message (Household employees).
- [ ] A screen that explains what the calculation will do with an entry (a note under each employee) uses the same rules as the
      calculation, in a unit-tested helper (Household employees: `employeeTaxes`).
- [ ] A screen for a return built elsewhere (the child's own return, an MFS leg) must have its answers actually reach that return: the
      dependent_own return built its own Form 8615 copy and read only the support answer from Kiddie income - the gate, filing status
      and five typed amounts did nothing. Trace each key from the save to the compute of the return it is meant for.
- [ ] "Earned income" means what the IRS worksheet says, not line 1z alone: Form 8615 counts Schedule 1 lines 3 and 6 (business and
      farm profit) too (Kiddie income).
- [ ] A statement figure is shown, not copied into the box: a box filled from statements and saved becomes a typed amount that overrides the
      statements forever (Child's int. & dividends). Show the total as the placeholder or a note; save only what the user typed.
- [ ] A screen on a person's tab is about that person: a household list of every child on each dependent's tab, with names and SSNs typed
      again, becomes the one child's question with the identity from the dependent record (Child's int. & dividends).
- [ ] An answer about a fact another screen owns (a date of birth) must not override that screen: the typed "born before January 2, 1961"
      replaced the date of birth on Identification for the senior deduction (Additional deductions). Read the fact; show where it came from.
- [ ] A figure one screen works out must reach every calculation that uses it, not only the one the screen was built for: the Puerto Rico
      exclusion from the territory screen reached no MAGI, while a box typed elsewhere did (Additional deductions). Grep every reader of
      the old key.
- [ ] A date is entered with the shared date control and saved as YYYY-MM-DD - never a text box with an "MM/DD/YYYY" hint: the calculation
      parses YYYY-MM-DD, so typed dates silently switched off every rule that reads them (Noncash charity: property held a year or less was
      never moved to cost and every bargain sale was short-term). Read the old typed values as dates on load (UI and mapper).
- [ ] A list that only reports what another screen deducts (Form 8283 vs the Standard or itemized deductions amounts) shows those amounts with a link
      and is checked against them in the compute - leaving out what the list itself adds to the deduction (a bargain sale's part given),
      or the check fires on a correct return (Noncash charity).
- [ ] A household list on a separate return: each spouse's return keeps that spouse's own entries and half of the joint ones ("Given by",
      MfsFormScoper) - otherwise the spouse's return reports the Family Head's (Noncash charity).
- [ ] A form with an eligibility part ("Stop here. Do not file this form") has every stop question asked or worked out from the return,
      and the calculation leaves the form out with a note when the answers say not to file it - Form 8379 was produced for a spouse legally
      obligated for the debt (Injured spouse).
- [ ] A figure taken from the return for another form uses the exact lines its instructions name: Form 8379 line 13a is the Forms W-2 income
      (line 1a), not line 1z, and line 18 includes Schedule 2 line 1z (Injured spouse).
- [ ] A screen that splits figures of the return shows the figure being split (the last computed amount) and the other part beside each
      box, and warns when the part typed is more than the whole (Injured spouse).
- [ ] A field map's semantic names are a claim: check each box name against the printed form before writing values into it - Form 8938's
      line 22 names had "jointly owned" on the "opened" box (Foreign assets). Render the page and compare positions.
- [ ] A form with a part per item (Form 8938 Part V / VI, one account and one asset per page 2) fills the first on the form and the rest as
      additional pages (`copies`), with the form's "additional statements" box and count (Foreign assets).
- [ ] A form filed "for each" item (each building, each property) is a list on the screen with one form per item - a single set of
      answers can't report two buildings (Low-income housing credit recapture). Keep the old single save readable as item 1.
- [ ] The form's own skip rules decide which lines are asked: "Skip lines 1-7 and go to line 8" if passed through on a K-1; "Only section
      42(j)(5) partnerships need to complete lines 16 and 17" - ask the routing question and leave the skipped lines blank on the form, not
      zero (Low-income housing credit recapture).
- [ ] A date on the form split into month / day / year boxes gets each part in its own box - the whole date in the month box is a wrong
      form (Mortgage subsidy recapture). Look at every date box on the preview.
- [ ] A "Do not complete this form" note on the form (a loan closed before 1991) is a rule: the screen says so and the calculation leaves
      the form out (Mortgage subsidy recapture).
- [ ] A figure filled from the return must be one the return has worked out at the point the calculation needs it; one worked out later
      that depends on this calculation (the QBI deduction for the business interest limit) stays typed, and the screen says why (Business
      interest limit).
- [ ] Check the rule still exists in the tax year: a repayment, recapture or phase-in can end. Form 5405's repayment ended with the
      2024 return ("2024 is the last year to file Form 5405"; 2025 Schedule 2 line 10 "Reserved for Future Use"), yet the app added
      it to 2025 and carried the balance into 2025. Read the form's What's New and the 1040 line's instruction for the year; hide the
      screen for later years (shell `lastYearOfForm`) and figure nothing (Homebuyer credit repayment).
- [ ] A "last year" of a schedule changes the amount: the final installment is the balance, not the usual 1/15 (Form 5405, 2024).
- [ ] Fields the screen shows in parts must be saved in parts: the Form 5695 main home's street / city / state / ZIP boxes were joined into
      one string on save and came back empty on every reopen. Check every box the screen shows is a saved key (item 24) (Home energy credits).
- [ ] The saved return must keep what the preview prints: out_form_5695 kept only a few totals, so a reloaded return showed most of
      Form 5695 blank. Compare the output mapper's columns with the lines the preview fills; keep the whole form (`form_json`) when the
      columns are a subset (Home energy credits).
- [ ] A rule the instructions state for "both credits" must reach both: the utility subsidy reduced only Part I (Home energy credits).
- [ ] Check WHO a rule is about before asking it: Form 8863 line 7 (the refundable part) is about the filer's age, support and parents; the
      screen asked about the student. Read the line's "you" / "the student" and ask about that person, from their own record where it has
      the answer (the date of birth) (Education credits).
- [ ] An answer saved under two keys must mean the same thing: "all Forms 1098-T entered?" was also saved as "received a Form 1098-T", so
      No barred the credit. Work the second fact out from the answers that state it (each school's line 22 question) (Education credits).
- [ ] Read a person's name from the key the owning screen saves: Identification (spouse) saves `spouseFirstNamefirstName`, not
      `spouseFirstName` - the spouse showed with no first name in pick lists (Education credits; also `statement-owner.ts`).
- [ ] An answer is cleared on save only by the question that hides it: the at-risk answers (this year's losses) were erased whenever
      "losses carried over?" was No (Suspended passive losses). Check each key `normalizeForSave` nulls against the `*ngIf` that shows it.
- [ ] A box the calculation uses for one case only must not be where a message sends other cases: the passive at-risk note told the user
      to type the carryover in a box applied only to a nonpassive K-1, and it was dropped as "not matched" (Suspended passive losses).
      Read every message that names the screen and check the box it names takes that case.
- [ ] A typed key the calculation matches a statement by (a partnership EIN) is a pick list of the person's own statements, saving the
      same key - and the calculation's owner check reads the statement's own number field (item E), not only `recipientTIN`.
- [ ] Where a carried-over amount goes can depend on this year's answer: a K-1 rental loss gets the special allowance only if actively
      participated in "both the year the loss arose and the current tax year" (Form 8582 Part IV) - otherwise Part V.
- [ ] A credit limit "based on the amount of tax" is the tax the other credits leave: check the form's own lines for what comes off
      first (Form 3800 line 10b) and that those credits are computed before it - the general business credit was limited by the
      whole tax, and Form 8801 ran before the credits its line 22 subtracts (General business credit). Check the compute order of
      every credit the form subtracts.
- [ ] A question the calculation uses as the gate of another return must be worded for that return: the spouse's "anything to add?"
      question was the whole claim on the spouse's separate return, and its help told a spouse who qualifies by age to answer No
      (Credit for the elderly or disabled). Grep the scoper for where each gate key goes.
- [ ] Facts on file decide which questions are asked: questions for a case the person's own record rules out (disability questions for
      someone 65 or older) are hidden and cleared, and the record is read from the key its screen saves (`spouseDateOfBirth`).
- [ ] A carryforward bridge must reach every path that figures the line: last year's Form 4952 line 7 filled only the Standard or
      itemized deductions path, not the Form 4952 the screen fills (Investment interest). Grep the bridge's reader and each form that has the line.
- [ ] Amounts the calculation adds from statements (Schedule K-1 code H interest, K-1 investment income) are named on the screen as
      "added for you", or the user types them again and they count twice (Investment interest).
- [ ] A label that names a line of last year's form must name the line the calculation reads: "2024 alternative minimum taxable
      income" fed Form 8801 line 14 (2024 Form 6251 line 10, the regular tax), so following the label credited the whole AMT
      (Prior-year minimum tax credit). Compare each label with the printed form's line it lands on.
- [ ] A line printed in parentheses on the form is subtracted - check the sign the calculation gives it (Form 8801 line 3 was added).
- [ ] Run the component's Karma spec (`npx ng test --watch=false --include=<spec>`) after a rebuild: removed getters and models fail to
      compile there while the dev build and e2e stay green (Credit for the elderly or disabled, Investment interest).
- [ ] A credit the buyer already received (transferred to the dealer, an advance payment) is reconciled, not claimed again: the
      transferred clean vehicle credit also went on Schedule 3, and the repayment when it didn't qualify reached no line (Clean vehicle
      credit). Read the form's "stop here" lines for the transfer and repayment paths.
- [ ] An answer that a form lists as a stop ("You can't claim a credit") must change the calculation: the seller's report answer and the
      used vehicle's model year rule gated nothing (Clean vehicle credit).
- [ ] A field the calculation reads must be one something sets: Form 8911 line 5 read `Schedule2Tax.totalTax`, which no code writes, so
      Schedule 2 line 1z never reached the limit (Alternative fuel vehicle refueling credit; the same on Form 8912). A "regular tax before
      credits" line is Form 1040 line 16 plus Schedule 2 line 1z, not line 18, which also has the AMT (Electric vehicle credit). Grep the
      setter of every getter a line uses.
- [ ] A screen that asks again for a statement the app already has (typed Form 1097-BTC rows next to the Form 1097-BTC statement
      screen) is a second source the calculation may read instead of the statements - check which one it reads, read the statements and
      list them with links (Credit for tax credit bonds).
- [ ] A value the calculation compares with codes ("NCREB", "QECB") must be a pick list of those codes: typed words never matched (Credit
      for tax credit bonds).
- [ ] A side effect of a credit (a deduction it reduces) follows the credit's own eligibility: Schedule A was cut by Form 8396 line 3
      when the interest went to a related person and no credit was allowed - and a fallback path repeated it (Mortgage interest credit).
      Grep every place the side effect is applied.
- [ ] A Credit Limit Worksheet's list of lines is checked one by one against the code that sums it (Schedule 3 line 6l was missing on
      Form 8396).
- [ ] A typed override of a figure the app computes (Schedule 8812 Credit Limit Worksheet B line 14) can only replace a right number
      with a wrong one - propose removing it (District of Columbia homebuyer credit).
- [ ] In help text, keep a form's name on one line ("Form 5405", not "Form" at a line end): the title is added only where the name
      matches as written, so a split name gets no IRS title (District of Columbia homebuyer credit).
- [ ] A default value saved in the screen's model (fplRegion "continental") answers the question for everyone who never touched
      it, and outranks what the app could work out (the address). Start blank and let the calculation fill it (Premium tax credit).
- [ ] Read how a tax-return preview ticks its checkboxes: Form 8962 lines 9 and 10 were drawn from two unrelated answers, after a
      renumbering left the field names behind (Premium tax credit).
- [ ] A rule for a past year only (the 2021 unemployment rule) is not a reason to ask - check the year in the instructions before
      keeping a question (Premium tax credit).
- [ ] A screening question the calculation needs as a switch (hadQualifiedBusinessIncomeInputs) can often be worked out from what is on
      file and what was entered - save it, don't ask it (Qualified business income deduction).
- [ ] A screen's own "estimate" that leaves out part of the calculation (statements) misleads - remove it; the return shows the result
      (Qualified business income deduction).
- [ ] `npx tsc -p tsconfig.app.json` does not check templates; read the dev server log after each template change (a `[entryId]`
      type error only showed there).
- [ ] Unit tests for new helpers (e.g. `id-validation.spec.ts`, `scenario-completeness.spec.ts`).
- [ ] Entry in `history.md`; commit and push us-tax-ui, us-tax-be (e2e / backend) and us-tax (docs).

## 12. SSN, ITIN and EIN: formatting is not part of the value

- [ ] Dashes and spaces in an SSN, ITIN or EIN are display only: the value is the 9 digits ("123-45-6789" is saved as
      "123456789", an EIN "12-3456789" as "123456789"). A masked value keeps its X's ("XXXXX1234").
- [ ] UI: every SSN / ITIN / EIN / TIN input uses `appTin` (`individual` | `ein` | `any`), which shows the value formatted
      and keeps only the digits in the model; placeholders may show the formatted example.
- [ ] Backend: the field name must be recognized by `InputNormalizer.isTinKey` (names ending in ssn / tin / ein, or
      listed in `EXTRA_TIN_KEYS`) so the save path strips it - add a new name to `EXTRA_TIN_KEYS` if it doesn't match.
      Nested rows (e.g. tips by employer) are covered.
- [ ] Old rows: V425 cleaned existing pf_* / se_* / dependent columns; a new TIN column needs the same clean-up if it
      can already hold formatted values.
- [ ] Output (printed forms, previews) formats the digits; values copied from statements stay digits only.
- [ ] e2e: type the value with dashes and check the saved value is digits only.
- [ ] Words the IRS instructions allow in place of the number are accepted and saved as spelled there (e.g. Form 2441
      provider: "Tax-Exempt", "LAFCP"; Form 8919 firm: "unknown"): `appTin` with `[tinWords]`.
- [ ] **An SSN (or ITIN) is always shown ###-##-####**, as on the Identification screen - never ##-####### (that layout
      is only for an EIN). Check every SSN field on the screen after typing it, after leaving it and after reopening the
      screen. With `appTin="any"` the layout is chosen from the field name (payer / employer / provider / firm ... ->
      EIN), so an SSN in a field whose name also says EIN or an entity (e.g. `buyerSsnOrEin`, `firmFederalIdNumber` of a
      firm that is a person) came out as an EIN. Use `appTin="individual"` when only an SSN / ITIN belongs there;
      when the screen knows whether it is a person or a business, bind `[tinShowAs]="... ? 'ssn' : 'ein'"`. An ITIN is
      always shown as an individual's; a field named for an SSN (`...Ssn...`) shows an SSN layout. e2e: assert the shown
      value (`toHaveValue('123-45-6789')`), not only the saved digits.

*From: owner 2026-11-03 (rule in `rules.md` "No formatting characters in the database"); applied on Tips (employer EIN).
SSN layout ###-##-####: owner 2026-11-05; fixed on Interest income (buyer SSN), Uncollected Social Security (firm
that is a person) and Child and dependent care (provider a person or a business, V431).*

## 13. Messages that quote the screen

- [ ] When a label or question changes, search the backend for messages that quote it (blocking `TaxReturnFlag`
      messages often name a question or checkbox in quotes) and update them, so the message still matches the screen.
- [ ] The same IRS check applies to those messages: a claim the help no longer makes must go from the message too.

*From: Medicaid waiver payments (home-sharing flag in `Line1WageComputations`).*

## 14. Show/hide eye on personal identifying information

- [ ] Every field that holds a person's identifying information is hidden once it has a value, with an eye button to
      show it: SSN / ITIN (filer, spouse, dependents and anyone else named on the screen, e.g. an alimony recipient or
      registered domestic partner), date of birth, IP PIN / self-select PIN / designee PIN, and bank routing and account
      numbers.
- [ ] Same pattern as Identification: `showSensitive[field]` + `toggleSensitive(field)`; the input's `[type]` is
      `password` when it has a value and is hidden (`inputTypeFor(field)`), `text` while empty or shown; a date field
      uses `<app-date-input [masked]="isMasked(field)">` (CSS mask, since a date can't be `type="password"`).
- [ ] The button sits in the label row before the help icon: `pi-eye` when hidden, `pi-eye-slash` when shown, with an
      `aria-label` "Show ..." / "Hide ...". Hidden is the default every time the screen opens.
- [ ] Masking is display only: the saved value is unchanged (digits only, item 12) and validation still runs on it.
- [ ] Not PII: a business's EIN (employer, payer). A field that can hold either (Form 8919's firm ID, which is an SSN
      when the firm is a person) gets the eye too.
- [ ] e2e: the value is hidden after typing and leaving the field, the eye shows it, and the saved value is right.

*From: owner 2026-11-04; existing on Identification, Filing status, Third party designee, Refund and amount owed,
Income adjustments (alimony recipient SSN).*

## 15. Clear in every section, Reset on every screen

- [ ] Every section (`<section class="section">`) has a Clear button in its header (`sectionClear` directive,
      `section.clear()`): it asks first ("Clear this section?") and blanks only that section's answers. A section
      without a heading gets one (e.g. "Chapter 11 bankruptcy"); a collapsible "Less common situations" panel carries
      Clear on its own heading.
- [ ] Every screen has Reset in the shared bottom bar (`<form-actions [showReset]="true" (reset)="resetScreen()">`):
      after asking ("Clear everything on this screen and start over?", `RESET_SCREEN_MESSAGE`) it restores the screen's
      blank model, saves it (partial save, no validation) and says "This screen was reset." Values imported from
      statements (Form W-2 totals) are kept.
- [ ] The screen uses the shared bar for Save (and Prev / Next where the sidebar order has them), not its own Save
      button; "Add ..." buttons sit above the bar. Save is never disabled for missing answers (save partial, warn).
- [ ] The Save button and the status message are reachable on every path of the screen, including after a "No" to
      the screening question.
- [ ] No keyboard-shortcut hints ("Ctrl+S") or other screen-only buttons in the bar.
- [ ] e2e: Reset asks, clears and saves blank; a section Clear blanks only that section.

*From: owner 2026-11-04 (Adoption expenses "Ctrl+S" hint; Clear and Reset on Employment, Tips, Medicaid waiver payments,
Uncollected Social Security, Combat pay, Child and dependent care, Adoption expenses).*

## 16. The same kind of field looks and works the same

- [ ] Compare every field with the fields beside it and with the same kind of field elsewhere on the screen (and on the
      other tab's copy): same control, same size and border, same label row with a help icon, a placeholder of the same
      kind. A field that looks different is usually built differently (owner 2026-11-05: Dividend income's "Who paid them
      (names for Schedule B)" was a bare browser input next to styled amount fields).
- [ ] A PrimeNG directive works only when its module is imported by the component: `pInputText` needs `InputTextModule`,
      `pTextarea` `TextareaModule`, `pButton` `ButtonModule`. Without it Angular raises no error - the element renders
      as a plain browser control (no `p-inputtext` class, different height and border). Check the component's
      `imports`, not the template. Quick audit: every file with `pInputText` must also name `InputTextModule`.
- [ ] Same markup for the same thing: help icons are `<i class="pi pi-info-circle help-icon" role="button"
      tabindex="0" aria-label="Help for ...">`, not a `<button>?</button>` on one question; every label sits in a
      `label-row`; a text field beside amount fields gets the same row layout.
- [ ] Exactly one help icon per question, in its label row - never inside a radio option after "Yes" or "Single" (a
      script that adds icons can run past labels that already have one). Quick audit: no `help-icon` between
      `class="radio-option"` and its closing `</div>`.
- [ ] Radio ids in repeated rows follow one pattern across screens: `<name>_yes_<row>` / `<name>_no_<row>` (Like-kind exchanges, Archer
      MSA / LTC) - a `<name>_<row>_yes` variant on one screen broke the spec written from the other.
- [ ] A question's `<label for>` points at the radio group's id, not at its Yes radio: `for="x_yes"` makes the question
      text part of the Yes radio's accessible name, so "Yes" is no longer found by role (`selectRadioOption`).
- [ ] Two fields that look alike must say how they differ (Dividend income: "Dividends with no Form 1099-DIV at all"
      and "Other dividends not on an entered Form 1099-DIV" had near-identical labels).
- [ ] e2e: assert the class (`toHaveClass(/p-inputtext/)`) and that the field's label row has a help icon; compare the
      height with a neighbouring field.

*From: owner 2026-11-05 (Dividend income, "Who paid them (names for Schedule B)").*

## 17. The bottom bar is the shared one, not the screen's own

- [ ] The screen ends with the shared `<form-actions>` bar (`components/form-actions.component.ts`): Prev on the left (Personal
      screens), Reset, then Save and Next on the right, in the same place and style on every screen. Not a Save button of the
      screen's own: no `<div class="form-actions">` / `form-actions-sticky` with a `pButton` Save, no floating or sticky
      bar, no second Save at the top.
- [ ] Save is never `[disabled]` for missing answers and never refused by an `isValid()` that returns early: the screen
      saves what is there and names what is still needed (`missingAnswers()`, "Saved. Still to answer ...").
- [ ] Delete the screen's own bar CSS (`.form-actions-sticky`, `.form-actions`) when switching, so no leftover rule
      restyles the shared bar.
- [ ] Quick audit: a component with `label="Save"`, `>Save<` or `form-actions-sticky` and no `<form-actions` is not
      compliant (44 personal screens on 2026-11-05 - see `outstanding.md`).
- [ ] e2e: `form-actions .form-actions-bar` is there, `.form-actions-sticky` is not, and Save sends the PUT with a question
      left unanswered.

*From: owner 2026-11-05 (IRA income: its own sticky Save bar, Save refused until the upload questions were answered).*

## 18. Screens are built the same way: one page that reveals its follow-up questions

- [ ] A screen is one page of sections, like Employment, Interest income or IRA income. A follow-up question appears in place,
      under the answer that needs it (`*ngIf` on the answer), not on another step. No step-by-step wizard: no Back / Continue
      buttons, no "Step N" label, no review step that repeats the answers with Edit buttons, no "next screen" wording.
- [ ] Converting a wizard: each step becomes a `<section class="section" sectionClear>` with a heading (a noun, not the
      step's question), shown under the same condition the step order used (Pension withdrawals: `visible(step)` walks the
      old `getNextScreen()`), so no follow-up logic is lost; side effects of "Continue" (clearing answers that no longer
      apply) move into `normalizeForSave()`; the review step is removed (the answers are already on the page).
- [ ] The shared bottom bar (item 17) is the only navigation; Save is never held back until a step is finished.
- [ ] Text that talks about steps ("select Continue", "on the next screens", "return here and continue") is reworded.
- [ ] Quick audit: `screenHistory`, `continueToNext`, `wizard-nav`, `currentScreen` or a `*Step` counter in a component.
- [ ] e2e: no `.wizard-nav` / `.step-label` / review section and no Continue button; answering a gating question shows its
      follow-up section on the same page; specs that clicked Continue or a review Edit button are updated.

*From: owner 2026-11-05 (Pension withdrawals: a 16-step wizard; "why not have the revealing ui as we have done for other
screens").*

## 19. Plain language

- [ ] Everyday words: "get" not "receive", "back payment" not "lump-sum back payment", "paid back" not "repaid beyond the
      benefits received". A form's own term (lump-sum election, base amount) appears once, in the help, with what it means.
- [ ] Years, not relative terms: "2024" / "that year" / "an earlier year", never "current-year", "prior-year" or "the tax
      year" (years from tax-year.ts).
- [ ] No program words: allocation, recomputation, override, worksheet support, previously reported, facts.
- [ ] A label names the figure and where it is on the form: "Taxable benefits on the 2024 return (Form 1040 line 6b)". A line
      number is shown only for years whose form has that line (Form 1040 lines 2a, 6a, 6b, 9, 10 are the same 2021-2025).
- [ ] Section notes say what the answer changes, in one or two short sentences, and are checked against the IRS source
      (the Social Security note claimed a "lower $25,000 base"; the base is $0 when the spouses lived together).
- [ ] One fact, one question: two questions that are each other's opposite ("lived with your spouse at any time?" /
      "lived apart all year?") become one, the other saved as its opposite in `normalizeForSave()` and read back from older
      saves on load (field removal needs owner sign-off).
- [ ] The same thing said once: no count badge, list and "entered" line all saying how many statements there are.

*From: owner 2026-11-05 (Social security benefits: "the language on the ui is complicated").*

## 20. Answers the app can work out are filled in, never forced

- [ ] For each question, ask: can it be answered from something already entered - the person's statements, another
      screen (Filing status, Identification), last year's return computed here, or the uploaded last-year Form 1040?
      List the candidates with their source and check each against the IRS meaning of the question before mapping
      (Pub. 915's "other income" is line 9 minus line 6b, not AGI).
- [ ] Fill only blanks, and only while the user hasn't answered: anything typed or saved wins, and the filled answer
      stays editable. Where the answer can't be fully worked out (a lump sum listed for several years with no split), fill
      what is known and say what is left.
- [ ] Say where it came from, under the answer or section: "We answered Yes because a Form SSA-1099 with your SSN is
      entered", "Filled in from your 2024 return. Check the figures." (`.auto-answer-note`).
- [ ] A conflict the user can still override (answered No while a statement with their SSN is on file) gets a non-blocking
      advisory from the compute naming both; a conflict that would make the return wrong blocks (non-overrideable,
      `[[feedback_household_facts_once_conflicts_block]]`).
- [ ] An election (a choice the IRS leaves to the filer, e.g. the lump-sum election) is never made for the user: the
      compute says when it would lower the tax, and doesn't use a chosen election that wouldn't.
- [ ] Blank vs zero in the source: a figure missing from a return computed here means none (0); a blank on an uploaded
      or read document may be a box that wasn't read, so it stays blank.
- [ ] A fact the household answers once (lived together, married) is read from its owning screen, not asked again; the
      screen says where it was answered.
- [ ] A filled amount comes from a statement the return does not already count: filling excluded territory wages from ordinary Forms
      W-2 (still on line 1a) counted them twice; the Form W-2AS, which the compute keeps off line 1a, is the right source (Income earned
      in a US territory).
- [ ] e2e: the filled value and its note; a typed value is kept on reopening; the conflict advisory.

*From: owner 2026-11-05 (Social security benefits: "could they be inferred ... always allow the user to override if it
does not cause any conflict": Yes from the statements, lump-sum rows from Form SSA-1099 box 3 / Form RRB-1099 boxes 7-9,
last year's figures from last year's return or upload, the lump-sum election suggestion).*

## 21. Every question earns its place, and every saved field can be reached

- [ ] For each question, find what reads it: the compute (`TaxReturnComputeService` and helpers), a blocking check or
      the screen's own reveal logic. A question nothing reads is removed from both copies, the help and the intake YAML,
      with a note if users would look for it ("SSI isn't taxed and isn't on Form SSA-1099, so leave it out"). Keep the
      column; remove the dead validator and its registry entries (`NonOverrideableFlags`) too.
- [ ] Two questions that are one fact turned around become one (item 19).
- [ ] The other way: every field the screen's model saves and the compute reads is shown on every copy where that person
      can have it (the spouse copy saved a terrorist-attack disability amount it never displayed). Quick audit: each key
      in the component's field lists (`exclusionsFields`, `allFieldDefs`) appears in the template.
- [ ] Removing or merging a question needs the owner's sign-off (field deletion), even when nothing reads it.
- [ ] Dropping a column: grep `db/changelog/changes/*.sql` for it too. A dual-write trigger or view that reads a dropped column
      makes every save of the screen fail with a 500 (`record "new" has no field ...`), and the Java unit tests never see it -
      only an e2e save does. Redefine the trigger function in the same migration (Standard or itemized deductions, V455 / V70).
- [ ] A question the app can work out from another screen (age 65 from the date of birth, the dependent's earned income from the
      return) is shown as a line with a link to where it comes from, not asked (item 20).
- [ ] "A valid SSN" in the instructions means one valid for employment: a number starting with 9 is an ITIN and must not pass a check
      that only tests the field is filled (Additional deductions: an ITIN got the tips, overtime and senior deductions).
- [ ] A "can't be more than" limit the user types is a limit that fails open when left blank - figure it from the return where the return
      has the figure, and name it in "Still to answer" otherwise (Additional deductions: the business tips limit).
- [ ] A date the law fixes ("loans originated after December 31, 2024") stays that date - it is not the tax year minus one (item 3).
- [ ] Statements added automatically next to typed rows: a return saved before had them typed too - match by what identifies them (the
      country) and count once, with a note, or every older return doubles (Foreign tax credit).
- [ ] One question doing two jobs (switching a credit on and silently dropping a deduction) is split or reworded so the answer means one
      thing; a return-level choice is asked once per return and read from that copy on a joint return (Foreign tax credit).
- [ ] A note that tells the user to enter both spouses' amounts on one copy while the other copy asks its own counts the second spouse
      twice - each copy asks only its own and the calculation combines them as the form says (Retirement savings credit).
- [ ] A test that passes with a fixture key nothing reads proves nothing: when a key is dropped, grep the tests for it and check each
      test still exercises the rule (three saver's credit tests had passed on a made-up key).
- [ ] A list the screen types again (qualifying children with names, SSNs and years of birth) when another screen keeps the same
      people (Dependents) reads them from there, with the verdict and a link; typed rows stay only for people that screen can't hold,
      and an older typed row matching a record counts once (Earned income credit).
- [ ] A flowchart's "you have a qualifying child" can mean the child meets the conditions without the SSN: follow each STOP to the
      exact question it belongs to before applying it (Earned income credit: head of household stop, Step 4 question 1).
- [ ] A substitute form (Form 4852 for a Form W-2) must reach every reader of the form it replaces, box by box: the Medicare wages
      and the social security and Medicare tax withheld reached no line while only wages and income tax did (Form 4852). Grep
      each replaced box's key for its readers.
- [ ] A note that tells the user to delete something the calculation already handles (a wrong W-2 the Form 4852 replaces by EIN) is
      a wrong claim: say what the calculation does and what it needs (the EIN), and list the statements with the verdict.
- [ ] A suggestion filled from the computed return uses the exact line the form names, with its exclusions: Form 4868 line 5 is
      Form 1040 line 33 without Schedule 3 line 10, not withholding plus estimated tax (Extension of time).
- [ ] A number the form has a printed space for (Form 1040 line 26's former spouse SSN) must reach the return: the screen saved it
      and no output field held it, so the box was always blank. For each saved answer that names a form box, find the box in the
      preview's field list and the value that fills it (Estimated tax payments).
- [ ] An amount the calculation adds from statements to a typed figure (Schedule K-1 (Form 1041) box 13 code A into the fourth estimated
      payment) is listed on the screen as added, with links, or the user types it too (Estimated tax payments).
- [ ] A form whose answers are facts the return already holds (Form 8862: the credit's prior disallowance, the children, the
      students' Form 8863 answers) is built from the return; the screen asks only what no screen holds (days, a citizenship
      answer) and shows the rest with links. Ask the question of the person the form names: line 4 asks about the filer, not the
      child (Credits after disallowance).
- [ ] Compare the screen's questions with the form's lines one by one: a yes/no where the form asks a number (days, an age)
      prints nothing on the form (Credits after disallowance).
- [ ] Check the sign: an item the screen enters as a payment or refundable credit must not be a tax. Line 13d was asked as a section
      965(i) triggering event - a tax owed, already entered on Other tax items - so a Yes turned it into a refund (Other payments /
      credits). Read the line's instruction for what it reports.
- [ ] A screen's spouse copy must be read where the return needs it: on a joint return the Other payments spouse copy was saved but
      never added (Other payments / credits). Grep the calculation for the spouse form id.
- [ ] Ask a household fact once: before keeping a question, grep the other screens' keys for the same fact (Puerto Rico residence
      was asked on Child Tax Credit settings and on Income earned in a US territory). Work it out from the screen that owns it.
- [ ] On a joint return, check which copy the calculation reads; a spouse copy that is saved but never read gets a note, not the
      questions (Child Tax Credit settings).
- [ ] A Yes / No that asks the user for a verdict the instructions work out ("Does <name> qualify for the Child Tax Credit?") is
      replaced by the facts the flowchart asks, with the verdict shown - and the special rules that change a test (a noncustodial
      parent's Form 8332 release) found before the old answer is removed, or someone loses a credit the old Yes gave (Dependent).
- [ ] A worked-out answer must leave records saved before the change as they were until the new questions are answered: key the
      new rule on an answer only the new screen asks (citizenship), or older free-text values decide against the user (Dependent).
- [ ] Before reviewing a screen, check it can be reached (a sidebar item in a menu, a link) and which record it saves into: a screen
      nobody can open that writes another screen's record with fewer fields erases the rest on save - remove it (Spouse).
- [ ] When a screen replaced older screens, list every key the calculation reads from the old forms too: Form 2210's box B amount,
      box E amount, Schedule AI and the 2024 filing status were read but could only be entered on an old screen with no menu item
      (Refund and amount owed).
- [ ] A spouse copy of a hub form must save: check the mapper's per-form-id switch covers the -spouse id (it saved nothing).
- [ ] Check help against this year's IRS changes: the 2025 instructions say paper refund checks generally stop from October 2025.
- [ ] Check every part of the preview prints something when it applies: a part with no source field (Form 8938 Parts III and IV) prints
      blank on every return. Grep the calculation for each part's field-name prefix (Foreign assets, second pass).
- [ ] Read a refinancing rule for the figure it limits by ("the outstanding balance of the refinanced loan as of the date of the
      refinancing") and make the label ask that figure (the screen asked the original principal).

*From: owner 2026-11-05 (Social security benefits: the three SSI questions removed, "why remove the SSI fields?" - unused
since D-6a-1; the spouse disability field shown).*

## 22. Both spouses: the spouse copy is complete and the checks read either spouse

- [ ] Return-level checks that read a screen's answers (statement upload gates, "every statement entered") read both
      copies: a joint return where only the spouse has the income must not be blocked by the Family Head's blank answer
      (Social Security and IRA income were always blocked; Dividend income had the same pattern).
- [ ] The spouse copy asks every per-person question the Family Head copy asks (upload question, nominee questions),
      reads the spouse's own identity fields (`spouseSsn` / `spouseDateOfBirth` on identification-spouse, not
      `ssn` / `dateOfBirth`) and lists only the spouse's statements (item 6).
- [ ] e2e: a joint return where only the spouse has the statements computes without the upload blocker once the spouse
      answers.

*From: owner 2026-11-05 (IRA income and Social security benefits: "add the spouse upload question").*

## 23. Statement fields the screen reads are real

- [ ] Every statement key a screen reads (`r.data['...']` for a row amount, a count, an inference) exists in that
      statement's model and mapper - grep the statement component and `*Mapper.java` for the name. A wrong key fails
      silently: the row shows $0.00 or the inference never fires (the Form RRB-1099 row read a key that doesn't exist;
      the right one is `netSSEBAmount`).
- [ ] Free-text boxes the IRS uses to carry a figure (Form SSA-1099's box 3 description "Box 3 includes $... paid in 2025
      for 2024") are parsed with a unit-tested helper, and an unreadable text leaves the answer blank.
- [ ] The statement entry LIST (`statementData.listEntries`) carries only ids: read amounts and SSNs from `getEntry` for each one.
      A screen that read them off the list showed $0 for every total and counted every household statement as the person's own,
      silently (Income adjustments). Same for the spouse's own SSN: `identification-spouse` keeps it as `spouseSsn`.
- [ ] e2e: seed the statement through the API with the real field names and check the screen shows the amount.

*From: Social security benefits (Form RRB-1099 row; lump sums read from the statements), 2026-11-05.*

## 24. Looks like the screens already fixed: shared styles, compared side by side

- [ ] The screen's sections sit inside `<div class="form-view">`: the shared styles in `styles.scss` (white section cards, small
      grey labels, the grey-filled inputs, the `.row` field grid) apply only there. Without it the sections have no card and
      the fields no box (Installment sales, 2026-11-06).
- [ ] No local CSS that redoes the shared look: no own `.field`, `.label-row`, `.help-icon`, `.section-instructions`, label
      colours or field grid in the component. Use `.row` for fields side by side.
- [ ] Inputs are grey-filled (`#F9FAFB`) with no border until focus - so never put them on a grey background: a repeated
      entry is a white card (`.row-card`, or its own `.section` as the firms on Uncollected Social Security), not the grey
      dashed `.section-item`, or the fields look like plain text until the mouse is over them.
- [ ] Each repeated entry (a sale, a firm, a year) has **Clear** (`sectionClear` on the card) and **Remove** (asks first:
      "Remove this ... ? This will delete the data ..."), in its header; a title from the entry (its description) when it has one.
- [ ] Add buttons are the plain `toolbar-button` used on the fixed screens, not PrimeNG `pButton` icon buttons.
- [ ] A component style that changes a shared rule (the `.row` grid) needs at least the shared rule's specificity: `.prop-row` alone
      loses to `.app-shell .form-view .row`, so write `.form-view .row.prop-row`. Check it in the screenshot, not in the CSS
      (Rental & royalty income: a lone amount still stretched across the card).
- [ ] A question with only a "Yes" radio (a checkbox in disguise) can never be answered No: every question gets Yes and No, with
      its label on the group (Rental & royalty income had six).
- [ ] `.row-card` is not a shared style: a screen that uses it for entry cards must give it the white card with a border (as on
      Social security benefits), or the entries run into the section (Business income, Rental & royalty income REMICs).
- [ ] Every field the screen shows is in the save payload and loaded back: a bound field left out of `save()` is erased by every
      save (Business property sales: the section 1231 lookback amount). Quick audit: each `[(ngModel)]` key appears in the payload.
- [ ] A link to an entry on another screen is saved by name, not by its position in that list - a position silently points elsewhere
      when the list is reordered (Business property sales: "rental:0").
- [ ] A message (flag) about the spouse's entry opens the spouse's copy: set the flag's `formId` to the spouse form when the
      checklist link table names only the taxpayer copy (Like-kind exchanges).
- [ ] A label built from `ownerDisplayName` + "'s" reads "you's" on the taxpayer tab: word it from the `CgWho` (poss / Poss) instead
      (Like-kind exchanges).
- [ ] A pick list of countries is the shared `data/foreign-countries.ts` (plus United States where a U.S. answer is valid), never a short
      copy with an "Other (type below)" placeholder that has no box - it saved "__other__" onto Form 2555 (Foreign income).
- [ ] A field that must match a name entered on another screen (an asset's business, farm or rental) is a pick list of that person's
      own names, saving the same text - not free text that silently fails to match (Depreciable assets).
- [ ] A pick list that mirrors a printed form uses the form's own choices (Form 4563 line 2 has Rented room / Rented house or apartment /
      Quarters furnished by employer / Purchased home - the screen had "Hotel"); a cases-by-place screen checks for each place what the IRS
      lets it do (Guam, CNMI and USVI residents exclude nothing on Form 1040) - Income earned in a US territory.
- [ ] Questions about all the entries of a list (Schedule C lines 46-47 about the vehicles) come after the entries, in the form's
      order, not before them.
- [ ] Before calling the screen done: take a screenshot of it with a filled-in entry and one of a fixed screen of the same
      section (Incomes: Uncollected Social Security has entries, a select, a date and an eye field) and compare them - section
      cards, label size, input fill, date field, Clear / Remove, add button, spacing between stacked questions.

*From: owner 2026-11-06 ("It does not have the look and feel of the previous screens ... The date fields look strange. The
sections are supposed to have Clear rather than Remove. Input field outline do not show until mouseover"). The same faults
were on Capital gain/loss and Social security benefits rows, fixed together.*

## 25. The screen's name: the sidebar label and the heading in the Incomes style

- [ ] The sidebar label names what the screen is about in plain words, as the Incomes labels do ("Interest income",
      "Pension withdrawals", "Income earned in a US territory") - no abbreviations or shorthand ("LIHC", "Alt fuel", "Prior
      min tax", "Elderly/Disabled"), no program words ("Interest expense" for investment interest, "Qualified business income"
      for the deduction), and accurate in number and scope ("Standard or itemized deductions", not "Standard deductions").
- [ ] A form tag only when the screen is built around one form, and always with the word: "(Form 6252)", "(Schedule C)" - never a
      bare number ("(5405)", "(3800)") or a statement in place of the form the screen fills ("(K-1)" for Form 8582). A screen
      that feeds several forms has no tag ("Self-employed health insurance and retirement plans": Form 7206 and Schedule 1).
- [ ] Sentence case: only the first word and proper names capitalized ("Electric vehicle credit", not "Electric Vehicle credit";
      "Earned income credit", not "Earned Income Credit").
- [ ] The heading is the sidebar name without the form tag, then the person: `<h3>Home energy credits (Dana)</h3>` - not the old
      "Form 8611 — Recapture of Low-Income Housing Credit" or "Form 8880 – Savings credit (taxpayer)" (the IRS title goes in the
      subtitle or help, item 5; names, not "taxpayer", item 8). The spouse and dependent copies use the same name.
- [ ] Renaming a screen: update everything that quotes the old name - the calculation's messages (`Open the \"<sidebar label>\"
      form`, checked by `NonOverrideableFlagMessagesTest`; item 13), `<form-link>` text and `returnLabel` on other screens, help and
      notes that name it, the e2e sidebar regexes and heading asserts, the checklist and `outstanding.md`. In a Java string a quoted
      name needs `\"` - a bare `"` breaks the build.
- [ ] e2e: the sidebar link shows the new label and the heading reads "<name> (<person>)".

*From: owner 2026-11-08 ("look at the titles of the forms in incomes section and then look at the titles in Deductions"): the
Deductions labels renamed in the Incomes style. Headings still in the old "Form NNNN — title" style (Forms 8611, 8828, 8938,
8990, 1116, 8880, "Earned Income Credit") are fixed when each screen is reviewed.*

## 26. Upload screens, two-path choices and values filled in from a document

- [ ] An upload screen has one drop zone inside the reading column, a real "Choose a file" button, the file limits, and one
      privacy line that says only what the code does (what is read, where the file is kept, that it can be deleted) and does not
      contradict the Privacy policy page.
- [ ] After the file is read there is ONE primary action that walks what was read, in order ("Check what we filled in": you, your
      spouse, each dependent), every result is a link, and what is still needed is listed by person. One message at a time: no
      stacked banners.
- [ ] A choice between two paths is one question with two equal answers in the Yes/No control, neither pre-selected - not a big
      control plus a small "skip" link. Next with nothing chosen is recorded as the answer that needs nothing; the answer can be
      changed in every state (the answers stay on screen; after an upload: Upload a different file / Delete).
- [ ] A value filled in from an uploaded document or from last year's return shows its source at the box ("from your 2025
      return", `<prefill-source>`) and in one note at the top, until the user saves the screen or changes the box. A value that may
      have changed (filing status: the one true on December 31 of the tax year) is asked ("is that still right?"), not kept silently.
- [ ] A screen the app can skip is skipped: last year's return prepared in the app is carried over instead of asking for an
      upload; the spouse's copy is not listed when your own upload was a joint return.

*From: the Last year's return screen review, 2026-12-12 (standard rules S27-S29 in
`ux-research/review-2026-12/forms/_standard.md`).*

---

## 27. Signpost pages, progress marks and steps shown only when they matter (added 2026-12-12 from the Amounts carried over screen)

- [ ] A page whose rows link to other screens shows, on each row, what is saved on the linked screen (the amount, or "Not
      entered"); the linked screen shows "Back to <this page>" (`FormNavigationService.openLinked`); the page has no input of its
      own for a value another screen owns, and one action completes it ("None of these apply to me").
- [ ] No tick, counter or "reviewed" mark that is held only while the page is open: a mark is worked out from saved data or a
      recorded answer, or it is removed. A Get started step has a case in `GetStartedStepsComponent.isDone`.
- [ ] A step that matters only to some people is listed only when something points to it (an uploaded document, a card on "What
      happened", a chosen statement, last year's return prepared here, a saved amount); each row says why it is listed; the rest
      sit in one closed "Other things ..." group; rare variants (alternative minimum tax versions) in a closed "Less common" group
      that is listed only when something points to them.
- [ ] The step bar, the sidebar's Get started list and Prev / Next come from one list (`ShellComponent.getGetStartedItems`); when
      the step is not listed, Your checklist carries one line that opens it. The same on the Spouse tab, from the spouse's own
      signals.
- [ ] A list of "everything that can ..." (carryovers) is checked against every screen that owns such a box and every bridge in
      the backend, and each row against the IRS form it names (form title, line, what carries); a guard test keeps the UI rows
      and the backend rows equal (`PriorYearCarryoverRowsTest`).
- [ ] Married users are told whose tab an amount goes on; an IRS rule that matters only to some (who takes a carryover after a
      joint return) is in help, quoted from the IRS text, not on the page.

## 28. Names of statements, long pick lists, destructive confirmations (added 2026-12-12 from the Your tax statements screen)

- [ ] A tax statement is named from the one table (`us-tax-ui/src/app/data/statement-forms.ts`: `statementName(id)`,
      `StatementSelectionService.getLabel`): plain words first, the form number second ("Wages from an employer (Form W-2)");
      never a hand-written "Form W-2 - Wage and Tax Statement". The official title is reachable, not leading.
- [ ] The words: "tax statement" at first mention on a screen, "statement" after that; never "document" or "tax document"; the
      sidebar section is "Tax Statements" ("add it under Tax Statements"). Backend messages use the same words
      (`BlockingFlagMessagesTest` knows the section by that name).
- [ ] No screen takes several files at once or works out what a file is (owner 2026-12-12): one statement, one screen, typed or
      uploaded there. A screen that lists statements links each to its own screen with a way back.
- [ ] A pick list of more than about twelve items: what the app knows is needed first (with the reason, the state and a link),
      then the common ones, the rest in ONE closed group by life area with a search by what is printed on the paper; nothing
      listed twice; items that cannot apply are listed only when something points to them (the search still finds them).
- [ ] A statement that has no place on a return is not offered (Form 1098-Q), one help line says why, and entries saved earlier
      are kept and stay reachable. Every place that offers statements agrees (the catalog, What happened, Your checklist, the
      backend catalog keeps the id only so saved entries can be read).
- [ ] A destructive confirmation says what is lost, how many and whose; it is skipped when nothing would be lost; a failed delete
      is said on the screen.
- [ ] When one list is shared by the household but entries belong to a person (by Social Security number), the screen says so
      on every tab that has other people.
- [ ] A suggestion worked out from last year's return is shown as a suggestion with its reason and an "Add" button - never
      ticked for the user.
- [ ] A template's type errors do not fail the unit tests: after changing a template run `npx ng build` (or check the served
      bundle holds a new string) before trusting an e2e run.

## 29. The situation picker, long tick lists, relevant screens (added 2026-12-12 from the What happened in 2026 screen)

- [ ] What applies is read from the ticks on "What happened in {year}" (`TaxScenarioService.idsFor(person)`): no screen keeps its
      own list. One shared list on a joint return, one per spouse on separate returns - a screen that reads the ticks reads this
      person's (`idsFor`), a household check reads `householdIds`.
- [ ] A long tick list: one column, one line per item, about twelve common items first, topics closed with "n ticked", rare
      items behind "Show less common", a search that finds every item (`utils/situation-lists.ts`). At most one short line under
      an item; the rule with its figures and form numbers is behind "About this".
- [ ] No tooltip or text from a source book, no internal id, no "x/y" counter that reads as a quota.
- [ ] A running result is below the controls; what a click did - and a failed save - is said next to the control clicked, and a
      failed save puts the control back.
- [ ] A fact another screen owns is said ("Already known: your spouse is added"), not asked again; what the app can work out is
      a suggestion with its reason and a button, never ticked for the user.
- [ ] A figure in a row is this year's IRS figure (name the instruction in the test), worded "about" when it depends on the person.
- [ ] Merging two situations: the merged one switches on every statement, screen and return form of its parts, adds no statement
      to the one it went into, and the old id is an alias so saved ticks still count (`SCENARIO_ALIASES`; the test compares with
      the frozen copy `data/tax-scenarios.frozen.ts` - never edit that file to make a test pass).
- [ ] A new input screen: decide what makes it relevant in production - a situation's `formIds`, `SITUATION_SCREENS`,
      `STATEMENT_SCREENS`, a fact, or always (`utils/screen-relevance.ts`); otherwise it is reachable only through "Show all
      screens". A new statement goes in `STATEMENT_SCREENS` or `STATEMENTS_WITHOUT_A_SCREEN` (a test checks).
- [ ] Check the screen with the production list on: set localStorage `taxbeans.sidebar.showAllScreens` to `false` and reload
      (or click the "Debug: ..." row at the bottom of the sidebar). A screen with saved answers must still be listed.
- [ ] Unticking removes only an empty statement the tick added; the row says what was removed and what stays and why.
- [ ] A link from a list of things to do opens the screen with "Back to ..." (`FormNavigationService.openLinked`) and lists only
      things to do - not the pages of the finished return.

## 30. Addresses, pre-set answers, one answer per return, the spouse's tab (added 2026-12-12 from the Personal screens)

- [ ] Personal is in flow order (About you, Your address, Marital and filing status, then the three short Form 1040 questions),
      one order for the sidebar, Prev / Next, the guided check and Your checklist (`ShellComponent.personalTaxpayerItems` /
      `personalSpouseItems` - never sorted). The other sections stay A-Z.
- [ ] The spouse's tab speaks about the spouse, to the Family Head: a Personal screen whose name says "you" has its own name on
      the spouse's id (names.json `after_spouse` -> gen.py; backend `ScreenNames`): title, sidebar, checklist row, link texts on
      spouse copies of other screens, backend messages. Grep "About you" on every spouse copy.
- [ ] A question the return has one box for: asked once on a joint return, on the Family Head's tab, for both; the spouse's copy
      is a pointer that is not listed unless it still holds old answers (`utils/personal-requirements.ts`:
      `ASKED_ON_FAMILY_HEAD_TAB_WHEN_JOINT`, `pointerHoldsOldAnswers`), shows what it holds and offers Clear all. The pointer's
      own words fit a joint return (no "separate return").
- [ ] A pre-set answer: reason shown, never over the user's answer, saved only by Save (no `[beforeNext]`, no save from a link),
      not where the app can see an exception. e2e: Next and Prev leave nothing saved; Save saves; a saved No stays No.
- [ ] A reader of statements checks whose each one is by the key that form really uses: Form 1099-DA keeps its boxes per copy
      (`copyA_recipient_tin`), so a reader of `recipientTIN` saw no owner. Seed the e2e with the keys the mapper reads.
- [ ] "Saved. Still to answer: ..." names each box by the label on the screen, in the screen's order; a box the form leaves to
      the filer (a foreign province) is not listed.
- [ ] ZIP sets an empty State and says so; a mismatch is a hint. A box only a rare form needs shows only with that form.
- [ ] Look at the spouse's copy beside the Family Head's: a rule in `styles.scss` that names only one of them draws the other
      differently (the spouse's address had a second card). Look at 1920 px wide too: boxes stay in one reading column.
- [ ] Placeholders show only the format; a control that changes a box's format changes the format line beside the box.

*From: owner 2026-12-12 (Your address, Crypto and other digital assets, Election campaign fund, Someone who can talk to the IRS).*

## 31. The home page, status words, lists that span people (added 2026-12-13 from the Your checklist screen)

- [ ] The return has one home page: first in the sidebar on every person tab, and where the app opens after sign-in once the
      set-up steps are done (a reload of the same tab keeps the page; a new user still starts on the first step).
- [ ] A band at the top says where the return stands and offers the next action as one button. It reads only what the app holds
      (the last worked-out result, its date in this visit, whether answers changed since) - month/day/year, "work out" not "compute".
- [ ] Problems first, must-fix on top; unfinished next; finished rows folded away behind "Show" - each list in its own order
      (Personal in the shell's flow order: read the shell's arrays, never re-sort).
- [ ] One list per RETURN: a joint return's list is on the Family Head tab, grouped You / Your spouse / each dependent; separate
      returns have one per spouse; a dependent with an own return has an own one. "dependent", never "child" unless known.
- [ ] Status words: To do, In progress, Done, Fix this (+ Optional, Not added yet). Buttons on a row: Start / Open. No amber on
      "To do", no empty-circle icon. The whole row is the click target; the button stays for the keyboard.
- [ ] Optional questions show "Optional" and never hold back "done". The count of what is left names only what holds it back.
- [ ] Every count on the page can be explained from the rows in sight (no "1 of 4" over seven rows; nothing that blocks "done"
      without a row that says so).
- [ ] A message row: the message, ONE button named by the screen it opens. No "In: ..." line, no second wording of the flag.
- [ ] A row about another person opens on that person's tab and "Back to ..." returns to the tab it came from.
- [ ] A read that failed says so and has a "Check again" button beside it - once, not twice on the page.
- [ ] A value bound in the shell's template never writes a signal while it is read (a temporary switch of the open tab inside a
      template binding throws NG0600 and leaves the screen half drawn) - read the names table instead.
- [ ] Render and LOOK at: the spouse's own list (separate returns), the list opened from a dependent's tab, a must-fix state,
      everything filled in, worked out, and the failed check.

*From: owner 2026-12-12 / screen review 2026-12-13 (Your checklist).*

## 32. Facts that are saved in more cases, a screen joined to the shell, looking after building (added 2026-12-13 from About you and Marital and filing status)

- [ ] A screen that now SAVES an existing field in more cases: list every backend reader of that field, say for each whether it
      is gated on the status / gate the field belonged to, and compute the same household with and without the extra value
      (same status, tax and messages) in a JUnit test. Prefer narrowing what the screen saves over changing the calculation.
- [ ] A screen that is only a pointer in some state (the spouse's copy on a joint return) is not listed in that state - and
      check what it still HOLDS: a value left there must not be read by the calculation in that state.
- [ ] A payload built from "what the saved form held" is checked for older names of the same boxes; empty a box, Save, reload:
      it must stay empty. Clear all must leave the saved form empty (read it back through the API).
- [ ] Outputs of a new screen are wired in the shell (a tab that appears, a tab that goes, "Back to ..." kept for a NEW person).
- [ ] One dialog text for one action, wherever it is offered; it says what is removed, what stays, what to check next.
- [ ] After building, LOOK at every state at 1366 and 1920 beside the screen before it in the sidebar: a card inside the card,
      a rule under the title, the legend's place, gaps between stacked questions, bold detail lines, grey rows, a box as wide
      as the column, two labels of one row on different lines, a button in a second colour, a sentence said twice, a missing
      space where two template parts meet ("2222- from").
- [ ] "Still to answer" names are the screen's labels; nothing is listed that the screen does not mark required.
- [ ] e2e: one helper per screen for its click sequence; a helper that opens a sidebar section re-checks it after the redraw.

*From: integration pass 2026-12-13 (About you, About your spouse, Marital and filing status).*

## 33. One Yes / No control (added 2026-12-13 from the shared-control pass)

- [ ] Every Yes / No question is an `<app-yes-no>` (standard S60). A raw two-answer radio pair on an input screen fails
      `src/app/yes-no-guard.spec.ts` (and the e2e source guard `yes-no-control-guard.spec.ts`) unless the screen is on the
      guard's allow-list with a count and a reason (a choice that is not a Yes / No question).
- [ ] Unanswered shows neither button chosen and is saved as before (null / absent); no answer is pre-chosen silently.
- [ ] The ids the screen had stay (`X_yes` / `X_no`, or `yesId` / `noId`), so tests and `label[for]` keep working.
- [ ] A handler that ran on a click of one answer now runs on a change of value: check that choosing the already-chosen
      answer again was not relied on, and that a declined "Answer No?" confirmation puts the buttons back (`writeValue`).
- [ ] Looked at: unanswered, Yes, No, the red state, a long question, a question inside a repeated card, your spouse's copy.

## 34. Per-item amounts, honoured gates, honest meters (added 2026-12-13 from the Adoption expenses screen)

- [ ] Amounts of a repeated item are kept with the item (standard S61): remove the FIRST of two filled items, Save, read the
      saved form back - every amount of the second item (not just one kind) is now on the first, and the second place is blank.
      A blank card in the middle is not dropped on Save (it would shift the next item's amounts). Keep any per-item screen state
      by the item object, not its index.
- [ ] A gate is honoured or the screen says what still counts (S62): answer No to the opening question with entries saved - the
      entries stay, the screen says "This screen still holds entries the return uses", and Clear all is offered. A question the
      calculation never reads (grep the field in the backend) is not asked; keep saving its old value when old data depends on it.
- [ ] A meter or an estimate compares like with like (S63); when the screen cannot work out the whole figure, show the last
      worked-out return's figures, and "Work out your return to see it" when there is none or it is out of date.
- [ ] A question whose answer decides which boxes show (a finality year, a status) is asked before the boxes, as one question
      with all its answers (rows, S59), mapped onto the saved fields; a box hidden by the answer stays while it holds an amount,
      marked "Not used on this return", so it can be cleared.
- [ ] A household form (one per return, S46) that lives in Incomes or Deductions: the shell's list for that section reads the
      same pointer rule as Personal (`ASKED_ON_FAMILY_HEAD_TAB_WHEN_JOINT`, `pointerHoldsOldAnswers`).
- [ ] A blank answer that makes the calculation pick a year or a rule silently becomes a stop (blocking, naming the screen) - and
      grep the e2e seeds that leave it blank: fix the seeds, not the rule.

*From: screen review 2026-12-13 (Adoption expenses; outstanding.md N-37).*

## 35. Required marks, pointer copies, spouse subclasses (added 2026-12-18 from the seven Incomes screens)

- [ ] A required mark must follow what the backend stops on, after taking off the amounts that are always taxed.
- [ ] A spouse copy that only points elsewhere says what old answers it holds and offers Clear all.
- [ ] Spouse copies of a screen are a subclass setting formId (not a copied file); specs built with Object.create must set formId.

*From: screen redesign 2026-12-18 (Tips, Paid as a contractor, Long-term care, Treaty claims, Sale of your home, Futures and
straddles, Opportunity funds; outstanding.md N-83).*

## 36. Dependent copies, count chips, shared saved rows (added 2026-12-19 from the five dependent-tab income screens)

- [ ] A count chip at 0 is a fact: neutral colours, never red.
- [ ] Two screens saving one row: both merge onto a fresh read.
- [ ] A dependent's copy names the dependent, links only to screens the dependent's tab lists, and skips household-only reads
      (filing status, last year, the Family Head's assets).

*From: screen builds 2026-12-19 (dependent's Jobs and wages, Tips, Tax on investment income, Foreign accounts and trusts, IRA
contributions, Car loan interest, Self-employment and business; outstanding.md N-84).*

## Screens reviewed

| Screen | Items applied | Date |
|---|---|---|
| Identification (Family Head, spouse) | 2, 3, 4 | 2026-11-02 |
| Address | 2, 4 | 2026-11-02 |
| Filing status | 2 | 2026-11-02 |
| Prior-year carryovers | 2, 7, 8 | 2026-11-03 |
| Digital assets | 1, 2, 3 | 2026-11-03 |
| Presidential election campaign | 1, 2 | 2026-11-03 |
| Third party designee | 2, 3, 4 | 2026-11-03 |
| Employment (Family Head, spouse, dependent) | 1, 2, 3, 5, 6, 7; 15 on 2026-11-04 | 2026-11-03 |
| Tips (Family Head, spouse, dependent) | 1, 2, 3, 5, 6, 7, 12; 15 on 2026-11-04 | 2026-11-03 |
| Medicaid waiver payments (Family Head, spouse, dependent) | 1, 2, 3, 5, 6, 7, 9, 12, 13 (second pass: 2, 3, 5, 7, 13); 15 | 2026-11-04 |
| Uncollected Social Security (Family Head, spouse, dependent) | 1, 2, 3, 4, 5, 6, 7, 8, 9, 12, 13, 14, 15 | 2026-11-04 |
| Combat pay election (Family Head, spouse) | 1, 2, 3, 5, 6, 7, 9, 15 | 2026-11-04 |
| Child and dependent care (Family Head, spouse copy) | 1, 2, 3, 4, 5, 6, 7, 9, 12, 13, 14, 15 | 2026-11-04 |
| Adoption expenses and benefits (Family Head, spouse copy) | 1, 2, 3, 5, 6, 7, 8, 9, 14, 15 | 2026-11-04 |
| Other earned income (Family Head, spouse copy) | 1, 2, 3, 5, 6, 7, 8, 9, 15 | 2026-11-05 |
| Interest income (Family Head, spouse copy) | 1, 2, 3, 5, 6, 7, 9, 12, 13, 14, 15 | 2026-11-05 |
| Dividend income (Family Head, spouse copy) | 1, 2, 3, 5, 6, 7, 9, 13, 15, 16 | 2026-11-05 |
| IRA income (Family Head, spouse copy) | 1, 2, 3, 5, 6, 7, 9, 13, 15, 16, 17 | 2026-11-05 |
| Pension withdrawals (Family Head, spouse copy) | 1, 2, 3, 5, 6, 7, 13, 15, 16, 17, 18 | 2026-11-05 |
| Social security benefits (Family Head, spouse copy) | 1, 2, 3, 5, 6, 7, 11, 13, 15, 16, 17, 19, 20, 21, 22, 23, 24 | 2026-11-06 |
| Capital gain/loss (Family Head, spouse, dependent) | 1-8, 11, 13, 15-24 | 2026-11-06 |
| Installment sales (Family Head, spouse) | 1-8, 11-17, 19, 20, 21, 24 | 2026-11-06 |
| Other incomes (Family Head, spouse) | 1-8, 11, 13, 15-24 | 2026-11-06 |
| Rental & royalty income (Family Head, spouse) | 1-8, 11-17, 19-24 | 2026-11-06 |
| Business income (Family Head, spouse) | 1-8, 11-17, 19-24 | 2026-11-06 |
| Farm income (Family Head, spouse) | 1-8, 11-17, 19-24 | 2026-11-06 |
| Farm rental (Family Head, spouse) | 1-8, 11-17, 19-24 | 2026-11-06 |
| Self-employment tax options (Family Head, spouse) | 1-8, 11-17, 19-21, 24 | 2026-11-06 |
| Depreciable assets (Family Head, spouse) | 1-8, 11-17, 19-21, 24 | 2026-11-06 |
| Business property sales (Family Head, spouse) | 1-8, 11-17, 19-24 | 2026-11-06 |
| Like-kind exchanges (Family Head, spouse) | 1-8, 11-17, 19-24 | 2026-11-06 |
| Business casualties and thefts (Family Head, spouse) | 1-9, 11, 13, 15-24 (second pass: 5, form titles in help) | 2026-11-06 |
| Income adjustments (Family Head, spouse) | 1-9, 11-24 | 2026-11-06 |
| HSA (Family Head, spouse) | 1-8, 11, 13-17, 19-24 | 2026-11-06 |
| Archer MSA / LTC (Family Head, spouse) | 1-8, 11-17, 19-24 | 2026-11-06 |
| Foreign income (Family Head, spouse) | 1-8, 11, 13-21, 24 | 2026-11-06 |
| Income earned in a US territory (Family Head, spouse) | 1-8, 11, 13-24 | 2026-11-07 |
| Lump-sum distributions (Family Head, spouse) | 1-8, 11, 13-24 | 2026-11-07 |
| Other tax items (Family Head, spouse) | 1-8, 11, 13-24 | 2026-11-07 |
| Household employees (Family Head, spouse) | 1-8, 11-17, 19-24 | 2026-11-07 |
| Kiddie income (dependent) | 1-8, 11, 13, 15-21, 24 | 2026-11-07 |
| Child's int. & dividends (dependent) | 1-8, 11-24 | 2026-11-07 |
| Additional deductions (Family Head, spouse) | 1-8, 11-24 | 2026-11-07 |
| Noncash charity (Form 8283; household, Family Head tab) | 1-8, 11, 13, 15-21, 24 | 2026-11-08 |
| Injured spouse (Form 8379; joint return, Family Head tab; moved to Applications) | 1-8, 11, 13, 15-21, 24 | 2026-11-08 |
| Foreign assets (Form 8938; household, Family Head tab; moved to Applications) | 1-8, 11, 13-21, 24, 25 | 2026-11-08 |
| Low-income housing credit recapture (Form 8611; household, Family Head tab; moved to Incomes) | 1-8, 11, 13, 15-21, 24, 25 | 2026-11-08 |
| Mortgage subsidy recapture (Form 8828; household, Family Head tab; moved to Incomes) | 1-8, 11, 13, 15-21, 24, 25 | 2026-11-08 |
| Business interest limit (Form 8990; Family Head and spouse copies) | 1-8, 11, 13, 15-21, 24, 25 | 2026-11-08 |
| Self-employed health insurance and retirement plans (Family Head, spouse) | 1-8, 11, 13, 15-21, 24, 25 | 2026-11-08 |
| Home office (Form 8829; Family Head, spouse) | 1-8, 11, 13, 15-21, 24, 25 | 2026-11-08 |
| Education credits (Form 8863; Family Head, spouse) | 1-8, 11-21, 24, 25 | 2026-11-08 |
| Home energy credits (Form 5695; Family Head, spouse) | 1-8, 11, 13, 15-21, 24, 25 | 2026-11-08 |
| Homebuyer credit repayment (Form 5405; Family Head, spouse; 2024 and earlier only) | 1-8, 11, 13, 15-21, 24, 25 | 2026-11-08 |
| Suspended passive losses (Form 8582; Family Head, spouse) | 1-8, 11, 13, 15-21, 23-25 | 2026-11-09 |
| General business credit (Form 3800; Family Head, spouse) | 1-8, 11, 13, 15-21, 24, 25 | 2026-11-09 |
| Credit for the elderly or disabled (Schedule R; Family Head, spouse) | 1-8, 11, 13, 15-21, 24, 25 | 2026-11-09 |
| Investment interest (Form 4952; Family Head, spouse) | 1-8, 11, 13, 15-21, 24, 25 | 2026-11-09 |
| Prior-year minimum tax credit (Form 8801; Family Head, spouse) | 1-8, 11, 13, 15-21, 24, 25 | 2026-11-09 |
| Clean vehicle credit (Form 8936; Family Head, spouse) | 1-8, 11, 13, 15-21, 24, 25 | 2026-11-09 |
| Alternative fuel vehicle refueling credit (Form 8911; Family Head, spouse) | 1-8, 11, 13, 15-21, 24, 25 | 2026-11-09 |
| Credit for tax credit bonds (Form 8912; Family Head, spouse) | 1-8, 11, 13, 15-21, 23-25 | 2026-11-09 |
| Electric vehicle credit (Form 8834; Family Head, spouse) | 1-8, 11, 13, 15-21, 24, 25 | 2026-11-09 |
| Mortgage interest credit (Form 8396; Family Head, spouse) | 1-8, 11, 13, 15-22, 24, 25 | 2026-11-09 |
| District of Columbia homebuyer credit (Form 8859; Family Head, spouse) | 1-8, 11, 13, 15-21, 24, 25 | 2026-11-09 |
| Premium tax credit (Form 8962; Family Head, spouse) | 1-8, 11, 13, 15-25 | 2026-11-09 |
| Qualified business income deduction (line 13a; Family Head, spouse) | 1-8, 11, 13, 15-25 | 2026-11-10 |
| Standard or itemized deductions (lines 12a-12e, Schedule A; Family Head, spouse) | 1-8, 11, 13, 15-25 | 2026-11-10 |
| Additional deductions (Schedule 1-A; Family Head, spouse; second pass) | 1-8, 11, 13, 15-25 | 2026-11-10 |
| Foreign tax credit (Form 1116; Family Head, spouse) | 1-8, 11, 13, 15-25 | 2026-11-10 |
| Retirement savings credit (Form 8880; Family Head, spouse) | 1-8, 11, 13, 15-25 | 2026-11-10 |
| Earned income credit (line 27a; Family Head, spouse) | 1-8, 11-25 | 2026-11-10 |
| Missing or wrong W-2 or 1099-R (Form 4852; Family Head, spouse) | 1-8, 11-25 | 2026-11-10 |
| Extension of time (Form 4868; Family Head, spouse) | 1-8, 11, 13, 15-25 | 2026-11-10 |
| Estimated tax payments (line 26; Family Head, spouse) | 1-8, 11-25 | 2026-11-10 |
| Credits after disallowance (Form 8862; Family Head, spouse) | 1-8, 11, 13, 15-25 | 2026-11-10 |
| Other payments / credits (Schedule 3 Part II; Family Head, spouse) | 1-8, 11, 13, 15-25 | 2026-11-10 |
| Injured spouse (Form 8379; second pass) | 9, 12, 14, 20-25 checked; line 20 figured, lines 6-9 shown | 2026-11-10 |
| Foreign assets (Form 8938; second pass) | 9, 12, 22, 23 checked; Parts III and IV filled, owners by name | 2026-11-10 |
| Child Tax Credit settings (Schedule 8812; Family Head, spouse) | 1-25; Puerto Rico worked out, joint spouse copy a note | 2026-11-10 |
| Dependent (Form 1040 Dependents section) | 1-25; credits worked out (Steps 1-5), rows 5-7 filled, eye on SSN and date of birth | 2026-11-10 |
| Spouse (legacy screen) | removed - unreachable duplicate of Identification (spouse) | 2026-11-10 |
| Refund and amount owed (lines 34-38, Form 8888, Form 2210 inputs; Family Head, spouse) | 1-25; moved to Applications, 2024 figures filled, box E worked out, spouse copy fixed | 2026-11-10 |
| Last year 1040 (upload) | skipped - owner 2026-11-10 | 2026-11-10 |
| Last year's return (Get started step 1; you, your spouse) | screen review 2026-12-12: one question, guided check, source tags, year two, schedules -> carryovers (item 26 added) | 2026-12-12 |
| Amounts carried over from last year (Get started step 4, only when relevant; you, your spouse) | screen review 2026-12-12: moved before Your checklist, listed only when relevant, one question, rows with reasons and saved amounts, no typing, 21 -> 29 rows, checklist line (item 27 added) | 2026-12-12 |
| Your tax statements (Get started step 3; you, your spouse; a dependent's copy under Tax Statements) | screen review 2026-12-12: only chooses statements (no upload, no sorting of files), Statements you will need with reasons / common / other closed and searchable, plain names from one table, Form 1098-Q not offered, section renamed Tax Statements (item 28 added) | 2026-12-12 |
| What happened in 2026 (Get started step 2; you, your spouse) | screen review 2026-12-12: one column, twelve common rows first, closed topics, rare rows behind a disclosure, help behind "About this", "You ticked" at the bottom, each tick says what it did, untick removes only an empty statement, one list per spouse on separate returns, 106 -> 102 situations, production list of relevant screens with "Show all screens" (item 29 added) | 2026-12-12 |
| Your address (Personal; you, your spouse) | screen review 2026-12-12: sub-headings, U.S. boxes first, residency pre-answered with its reason, ZIP sets State, County only with Form 4547, spouse copy "same as yours" (item 30 added) | 2026-12-12 |
| Crypto and other digital assets (Personal; you, your spouse) | screen review 2026-12-12: one answer per return, pre-set Yes from a Form 1099-DA saved only on Save, No warns, next steps in place, spouse pointer | 2026-12-12 |
| Election campaign fund ($3 choice) (Personal; you, your spouse) | screen review 2026-12-12: optional, both choices on the Family Head's screen on a joint return | 2026-12-12 |
| Someone who can talk to the IRS for you (Personal; you, your spouse) | screen review 2026-12-12: optional, note after Yes, any five digits, outside-U.S. tick states the format, spouse pointer with Clear all | 2026-12-12 |
| About you / About your spouse (Personal) | screen review 2026-12-13: rare items in a closed group, date of birth as typed, number hidden with show / hide, occupation not required, spouse copy speaks about the spouse; item 32 | 2026-12-13 |
| Marital and filing status (Personal; you, your spouse) | screen review 2026-12-13: facts first, suggested status, not-available rows with the reason, Your household, one Remove spouse dialog, spouse copy not listed on a joint return; item 32 | 2026-12-13 |
| Adoption expenses (Incomes; Family Head; the spouse's copy a pointer on a joint return, a full screen on separate returns) | screen review 2026-12-13: one screen per joint return, "Is the adoption final?" with three answers driving the cost boxes, "claiming the credit" dropped, result line from the worked-out return, Remove keeps each child's amounts, foreign child not asked about special needs, blank finality with costs stops the return, married-filing-separately tests only on separate returns; items 1-34 (item 34 added) | 2026-12-13 |
| About <name> / Add a dependent (Personal; dependent's tab) | screen review 2026-12-14: identity card first, the rest after the date of birth; lived-with-you Yes / No then months; one citizenship question; own support pre-set No for a young child with no income statements; disability under 19 and marriage under 16 in Less common situations; boxed result line; Trump account and own return split off; last year's dependents marked with Remove; items 1-34 | 2026-12-14 |
| Own tax return (Personal; dependent's tab) | screen review 2026-12-14: "Does <name> need to file a tax return?" (the existing switch, on Save; 2026 Chart B in help); own-return screens listed only after Yes; household address (changeable) and the dependent's own digital assets answer, a blank stops that return; last year's Form 2210 figures | 2026-12-14 |
| Trump account (Personal; dependent's tab) | screen review 2026-12-14: Form 4547 as the adult's election; listed only for a child born after the tax year - 17 or with a saved election; state / country pick lists | 2026-12-14 |
| Jobs and wages (W-2) (Incomes; dependent's tab) | screen build 2026-12-19: Chart C sentence in help, count chips neutral at 0, Tips tick; item 36 | 2026-12-19 |
| Tips not counted in {first}'s W-2 pay (Incomes; dependent's tab, tips-dependent) | screen build 2026-12-19: listed only with a W-2 showing tips or saved answers, pre-filled from the dependent's W-2s; item 36 | 2026-12-19 |
| Tax on {first}'s investment income (Incomes; dependent's tab, kiddie-income-dependent) | reviewed and built 2026-12-19: a non-child dependent's parent figures (V799), hidden when the age rule rules Form 8615 out; item 36 | 2026-12-19 |
| Foreign accounts and trusts (Incomes; dependent's tab, foreign-accounts-dependent - new) | reviewed and built 2026-12-19: Schedule B Part III off the kiddie screen, line 7b country (V799); item 36 | 2026-12-19 |
| IRA contributions (Incomes; dependent's tab, income-adjustments-dependent) | reviewed and built 2026-12-19: excess taken out by the due date, a note when no pay is on file | 2026-12-19 |
| Car loan interest (Deductions; dependent's tab, additional-deductions-dependent) | reviewed and built 2026-12-19: tidied | 2026-12-19 |
| Self-employment and business, Form 4852, Sale of business or rental property, Forms 4562 / 8829, SE special cases (dependent's tab) | built 2026-12-19 (V798, owner N-15 P1); item 36 | 2026-12-19 |
| You (legacy screen) | removed - unreachable duplicate of Identification and Address | 2026-11-10 |

Screens reviewed before an item existed may still need it (e.g. item 5 Form names and item 6 Links were added with
Employment, after the earlier screens).
