**Adoption expenses screen review (2026-12-13, outstanding.md N-37; no migration, no new saved field).** (1) A household form that lives outside Personal (Form 8839 in Incomes) uses the same one-answer-per-return rule as the Personal pointers: its spouse id is in `ASKED_ON_FAMILY_HEAD_TAB_WHEN_JOINT`, `pointerHoldsOldAnswers` says when the spouse's copy still holds entries (`holdsEntries`), and the shell's spouse Incomes list reads the same rule; the screen itself shows the pointer (`pointerOnly`) with Clear all. The backend merge of the two copies stays for old data. (2) A question with three answers that maps onto two saved fields ("Is the adoption final?" -> `adoptionFinalByTaxYearEnd` + `adoptionFinalYear`) keeps its rules in a small util (`utils/adoption-screen.ts`: `finalityChoice` / `applyFinalityChoice` / `costBoxes`), and a choice not yet savable ("an earlier year" with the year blank) is remembered by the CHILD OBJECT (WeakSet), never by index. (3) Per-child amount maps keyed `child{N}<suffix>` are shifted together on Remove (`shiftChildAmounts`); Save drops only TRAILING blank cards with no amounts. (4) A blank that makes the calculation choose a year silently is a stop: `AdoptionLine5Timing` raises `ADOPTION_CREDIT_FINALITY_REQUIRED` (blocking, overrideable) and claims nothing; e2e seeds with costs must carry a finality. (5) A foreign child is never a child with special needs: `AdoptionForeignSpecialNeeds.apply` (called inside `AdoptionChildEligibility.eligibleOnly`, no new call site in TaxReturnComputeService) sets `hasSpecialNeeds` false with the notice `ADOPTION_FOREIGN_CHILD_NOT_SPECIAL_NEEDS`. (6) Screen dollar limits come from `GET /api/reference-data` (`ADOPTION_LINE11B_REFUNDABLE_CAP` added) and are passed into the help builder (`adoptionHelp(who, limits)`), never typed into text; a result on an input screen is read from the last worked-out return (`adoptionResult`), never worked out in the browser.

**Figure fixes that add a saved field (2026-12-13, V744-V747, outstanding.md N-32 (2), (4), (6), (7)).** (1) A rate that
changes inside the tax year is two boxes, never one box and an average: the existing box keeps the first period and a new box
takes the second (`medicalMilesDriven` / `medicalMilesDrivenAfterJune30`, as the moving and business miles), and ONE small class
turns the boxes into dollars (`MedicalMileage.amount`) - every reader calls it, none multiplies by a rate itself. (2) An amount
the IRS asks per activity / per form is saved per item, as a JSON list on the person's existing row keyed by the item
(`k1AtRiskAmounts` by `k1Key`, `pficFunds`); a new table is not needed for a list the person types (no trigger, nothing to add
to `UserDataBulkDelete`, no new form id). (3) When a single saved amount becomes a list, the old column STAYS and is still read
for a form saved before the change, by the old code path left untouched (`Form8621Funds.combined` falls back to
`Form8621Spouses.combined`; `K1AtRisk.passiveCap` keeps the group limit for the K-1s with no row). The screen no longer shows
the single box: it moves the old value into the list (or shows it in a note) and Save blanks it. A per-item amount always wins
over the single one. (4) A list key the two copies of a joint return each own is a SPECIAL key of the merge
(`LINE16_TAX_SPECIAL_KEYS`) and is read from each copy, not from the merged copy; `Line16TaxMergeKeysTest` fails otherwise.
(5) "Not subject to the limit" is its own saved answer, not a No to "does the form apply": the form can still be required for
one part (Form 8990 for a partnership's excess business interest expense) while the limit does not apply to the filer
(`Form8990SmallBusiness`); such a form carries only the lines the IRS text names and no worked-out limit lines. (6) A Karma
test that renders a screen with `fixture.detectChanges()` starts the component's own load: render first, then `await
ngOnInit()` again and check, or Save is refused while the first load is still on its way. (7) A statement's owner in the UI is
read from the form's own recipient box (`STATEMENT_PERSON_TIN`: `part2EShareholderIdentifyingNumber` for Schedule K-1 (Form
1120-S), `part2EPartnerSsnOrTin` for Form 1065) - an e2e seed with only `recipientTIN` shows no row on a per-K-1 screen.

**Figure fixes from the owner's answers (2026-12-13, outstanding.md N-32 / N-34).** (1) An amount a tax statement already
carries is not asked a second time: the screen shows the statement's amount as read-only text with where it came from and asks
only the choice the IRS gives the filer; a box to type the amount shows only when the person has no such statement on file.
When both exist the STATEMENT wins, the screen names the amount it replaces, and Save writes the statement's amount
(`utils/combat-pay-from-w2.ts` + `CombatPayCreditOnly.fromW2s` are the pattern; an existing saved amount can serve as the
choice - above zero = yes - so no new field is needed). (2) Boxes that are filled from statements are filled EACH ON ITS OWN:
a typed amount (0 included) replaces the statement amount of that box only, never of its neighbour
(`Form1098RentalLink.withUnlinkedInterest`); the UI helper that mirrors the fill (`pointsFrom1098`) must follow the same rule.
(3) A carryforward from an earlier year does not depend on this year's eligibility for the same credit: this year's lines are
blank, the carryforward lines are still worked out and the form still goes with the return (`Form8396Rules.filed`); a screen
must not hide or wipe the carryforward boxes when this year's answer is "not eligible". (4) An amount that has no line to go
to is ignored with a plain notice naming the screen - it does not stop the return (`AdoptionEarlierYearBenefits`); a stop is
kept only where the return would be wrong. (5) On separate returns an election that each return makes on its own (Form 1040
line 6c) is asked on that person's own screen and saved in that person's form; on a joint return it is asked once, on the
Family Head's screen, and the spouse's screen clears its own copy on Save. (6) A yearly dollar limit comes from the IRS text in
`docs/books/<year>` and the comment quotes the sentence (`ReferenceData.SE_RETIREMENT_DOLLAR_CAP`, Notice 2025-67). (7) e2e:
Playwright `--shard` does not split one spec file - run parts of a long spec by `file.spec.ts:LINE` (about 20 s a test, so
at most 6 per 170-second call); a helper flag raised from a function that runs more than once per return must not be added
twice (`CombatPayCreditOnly.add`).

**About you and Marital and filing status (2026-12-13).** (1) The filing status screen asks the FACTS first and saves them in
their existing fields whatever status is chosen (`marriedForYear`, `livingArrangement`, `headKeptUpOwnHome`,
`qssSpouseDateOfDeath`). So a backend reader of one of these fields must be gated on the filing status it belongs to - never
read a fact "because it is there" (`FilingStatusScreenSavedFactsTest` computes each household with and without the extra
values; add the new reader's case to it). The spouse's own status (`filing-status-spouse`) counts only while the Family Head
files separately; on a joint return its screen is a pointer and is not listed. (2) A payload built from a saved form must not
send back an older name of the same box: the spouse's identification is read merged with the old `spouse` form, and the server
falls back to `firstName` / `ssn` when the prefixed value is blank - an emptied box came back (`aboutPersonPayload` drops the
unprefixed names). (3) "Still to answer" names are the screen's own labels, from one place (`personal-requirements.ts`:
`FILING_STATUS_QUESTIONS`, `CITIZENSHIP_QUESTION_NAME`); Occupation is not required. (4) Remove spouse has ONE dialog text
(`REMOVE_SPOUSE_DIALOG`), used by the household list and the spouse tab's button. (5) A required date writes `required` on
`app-date-input` (the box gets aria-required); never set the attribute from outside. (6) A panel or a group inside a form card
must not use the class names `actions` or `section` for its own layout - the shared styles centre the first and draw a card
round the second (`styles.scss`); a screen with one plain section is added to the no-inner-card rule there. (7) e2e: choose a
filing status with `helpers/filing-status.ts` (`chooseFilingStatus`), open the rare group of About you with
`helpers/about-person.ts`; `'Family Head'` in `selectPersonTab` means the first tab. A sidebar helper that opens a section must
check that it is still open after the click's redraw before reading it.

**Which input screens the sidebar lists: all in development, only the relevant ones in production (owner 2026-12-12, standard S40).**
ONE function decides it - `us-tax-ui/src/app/utils/screen-relevance.ts` (`relevanceOf`) - for the sidebar, Prev / Next and Your
checklist; never write a second rule. A screen is relevant when it is always needed (Get started, Personal, Refund and amount
owed, every screen of a dependent's tab), is open now, holds saved answers, is switched on by a ticked situation (its `formIds`
or `SITUATION_SCREENS`), is used by a tax statement the person has (`STATEMENT_SCREENS`), or is needed by a household fact (a
dependent -> Child Tax Credit settings; separate returns -> Standard or itemized deductions). Two additions always hold:
(a) a screen that holds saved answers is ALWAYS listed, ticked or not; (b) production keeps a way to every other screen -
"Show all screens" at the bottom of the sidebar, per browser session, changing no saved tick. The switch is in
`utils/debug-aids.ts` (`showAllScreens`), built like the Tax Return list's: production = relevant only; development = all,
unless localStorage `taxbeans.sidebar.showAllScreens` is `false` (the e2e test of the production rule sets it;
`sidebar-relevant-screens.spec.ts`). A new input screen must be given its signal, or it is reachable in production only through
"Show all screens"; a new statement goes in `STATEMENT_SCREENS` or `STATEMENTS_WITHOUT_A_SCREEN`. Names of screens for links
and messages come from the full list (`getMenuSections(true)`), never from what happens to be listed.

**Whose ticks on "What happened in {year}" (owner 2026-12-12, standard S37).** One return together (or no spouse): ONE shared
set. Separate returns: one set per spouse - both start with the shared set (nothing is lost), each then ticks and unticks
their own. Back to one return: the two sets merge (union). Stored in the one existing column `pf_tax_scenarios.scenario_ids`: a
JSON array for one set, `{"head": [...], "spouse": [...]}` for two (`TaxScenariosResource`). Nothing merges or splits before the
filing status and the list of returns are read (`TaxScenarioService.setMode`). A screen that reads the ticks for a person uses
`idsFor(person)`; a household check uses `householdIds`; never read `selectedIds` for a spouse. A dependent has no set. A
situation is never deleted from the catalog without an alias (`SCENARIO_ALIASES`), and a merge must pass the frozen-mapping test.

**Unticking removes only an empty statement the tick added (owner 2026-12-12, standard S41).** Unticking a situation takes a
tax statement off the list only when ALL hold: the tick added it (not one ticked on Your tax statements, not the Form W-2 that
is there from the start), no entry of it holds data - anyone's in the household - and no other ticked situation needs it
(`utils/situation-lists.ts` `planUntick`). When the entries cannot be read nothing is removed. A statement that stays is named
with the reason. Unticking never deletes answers saved on a screen; that screen stays listed because it holds them.

**One statement, one screen; the word is "Tax Statements" (owner 2026-12-12, standard S33-S36).** There is NO multi-file upload
and NO automatic recognition of statement types - do not build or propose "drop all your documents, we sort them". Each statement
is typed or uploaded on its own statement screen. "Your tax statements" (form id `statements-select`, Get started step 3; a
dependent's copy under Tax Statements) only chooses which statements the household has: "Statements you will need" (the ticked
cards of What happened + what is already entered, each with its reason, state and an "Enter or upload" link opened with
`FormNavigationService.openLinked`), about twelve common statements, one closed searchable "Other statements" group by life area
(`utils/statements-picker.ts`). Names: ONE table, `us-tax-ui/src/app/data/statement-forms.ts` - `plain` first, the form number
(`label`) second, the IRS title (`description`) reachable; use `statementName(id)` / `StatementSelectionService.getLabel(id)`
everywhere a user reads a statement's name (picker, sidebar: plain name + form number as the second line, checklist, dialogs,
messages). Words: "tax statement" at first mention on a screen, "statement" after; never "document"; the sidebar section label is
`STATEMENTS_SECTION` = "Tax Statements" (shell) and messages say "under Tax Statements" (`BlockingFlagMessagesTest` accepts that
as a place). e2e: `helpers/ui-flow.ts` holds the label (`STATEMENTS_SECTION`; a helper still given 'Statements' maps it),
`statementsSidebarSection(page)`, and `revealStatementCard(page, formId)` for a card in the closed group. Form 1098-Q is
`notOffered` (for the filer's records); the id stays in the UI and backend catalogs only so entries saved earlier can be read and
deleted. Territory wage forms (`territory`) are listed only when the "lived or worked in a territory" card is ticked, the form is
ticked or it has an entry; the search finds them always. Internal ids, URLs, field names and code identifiers did not change.

**"Amounts carried over from last year" is a conditional Get started step with no data of its own (owner 2026-12-12, standard S30-S32).**
Order: Last year's return, What happened in {year}, Your tax statements, Amounts carried over from last year (only when relevant),
Your checklist - one list (`ShellComponent.getGetStartedItems`) feeds the step bar, the sidebar and Prev / Next. Relevant =
`CarryoverRelevanceService.view(person).relevant`: (a) the uploaded return holds a form a row names (`PriorYearAttachedForms`, 25
headings), (b) a ticked card or chosen statement a row names, (c) last year's return prepared here left an amount for a row, (d) an
amount is saved on a row's owning screen (`GET /api/prior-year-carryovers`). Not relevant -> Your checklist shows one line that
opens the screen. The rows are `us-tax-ui/src/app/data/carryover-rows.ts`; the amounts the backend reads for each row are
`PriorYearCarryoverRows` (same keys - `PriorYearCarryoverRowsTest` fails when the two lists differ). A new carryover box on any
screen needs a row in BOTH lists, checked against the IRS form. The screen never types or saves an amount, never says an amount is
"entered" unless the owning screen holds it, and links with `FormNavigationService.openLinked` so the target shows "Back to ...".
Its "done" answer is kept in the browser (per user, tax year and person tab; no saved field) and an amount saved on an owning
screen also ticks the step.

**Values filled in for the user from last year's return name their source until confirmed (2026-12-12, standard S29).**
A personal screen that the upload of last year's return (or the carry-over from last year's return in the app) can fill carries
`<prefill-source formId="...">` inside its `.form-card`: one note plus a "from your 2025 return" tag at each filled box, matched
by the label's `for` (the saved field name) or `#<field>Label`. Saving the screen confirms it: `PersonalDataService.lastSaved`
-> `PrefillSourceService.confirm` -> `POST /api/prior-year-1040/confirm` (the upload's summary JSON; no column). A new field the
pre-fill writes needs a label the tag can find. Filing status is never decided from last year: it is pre-filled (never "Married
filing separately") and the screen asks "is that still right?" - status is the one true on December 31 of the tax year.

**A guided check across person tabs goes through `FormNavigationService.startReview` (2026-12-12).** Steps are
`{person, dependentId?, formId, missing[]}` in the order you / your spouse / each dependent; the shell renders
`review-pass-bar` while the open screen is the current step and asks "Leave without saving?" before moving. Do not build a
second walker; `PriorYear1040Review` (upload) and `PriorYearCarryOverService.steps` (year two) produce the steps.

**"Last year's return": the answer is always recorded and always changeable (owner 2026-12-12).** Next with nothing chosen
calls skip (form-actions `beforeNext`); "No" is the `skipped` status; the two answers stay on screen until a file is read; after
that Upload a different file / Delete. A screen-level choice between two paths is one question with two equal answers (S28).

**On a separate return the W-2 list still holds the other spouse's Forms W-2 - read it through `Line1aW2s.ofThisReturn` (2026-12-06).**
`ownEntriesBeforeSplit(uid, "w-2")` keeps both spouses' W-2s on an MFS return for the community-property split; only line 1a
(`computeLine1aWages`) drops the other spouse's by box a. Any new reader that sums W-2 boxes for THIS return (a copy of line 1a,
box 4 / 6, a box 12 code) passes `Line1aW2s.ofThisReturn(w2Entries, filingStatus, spouse)`; only readers that need the other
spouse on purpose (IRA spouse coverage, Form 2441 spouse earned income) take the full list. A copy of line 1a goes through
`sumW2WagesAfterCarveOuts`, which also adds the Form 2106 excess and takes off the chapter 11 estate wages, as line 1a does.

**An inline comment goes at the END of a line - after a scripted spec edit, list the specs (2026-12-04).** Agents re-pinning
specs inserted `// 2026: ...` in the middle of object literals, commenting out the rest of the line: 3 files stopped parsing and 8
tests silently lost inputs (a dropped `propertyDescription` unlinked a casualty, a dropped `sellingExpenses` changed a sale). After
editing specs, run `npx playwright test --list` (every file must load) and diff-scan added lines for a key that moved from code
into a comment.

**Only 2026 returns: the rules are 2026's, and the year in a message comes from the return (owner 2026-12-03).** There is no 2025
return, so constants and logic change in place - no year branches. A message that means "this year" or "last year" builds the
year from `ReferenceData.computeYear()` (minus 1); a citation names the instructions without an edition year; statutory dates
(September 30, 2025; July 4, 2025; December 31, 2025) stay literal. A 2026 rule taken from the statute because the form or its
instructions aren't published is marked "RE-CHECK (outstanding.md)" in the code and listed in outstanding.md 1A #48.

**Form 8962 (2026): no credit above 400% of the poverty line and no repayment limit (2026-12-04, V631).** Line 6 "Did you enter
401% on line 5?" is Yes above 400% and below 100% unless APTC was paid (the Marketplace-estimate relief); Yes - and MFS without
Exception 2, which skips lines 6-8b - leaves lines 7-8b and columns (a)-(e) blank, line 24 = 0 and the whole APTC repaid. Table 5
is gone: line 27 goes to Schedule 2 line 1a in full (lines 28-29 reserved). The lawfully-present-alien exception ended after 2025.
Earlier Table 5 / 15,060 notes further down describe the 2025 rules.

**A 2026 template's box names follow meaning, not the printed line - fill by meaning and check the printed position (2026-12-03).**
The Schedule 1-A, 2, 3 and A semantic CSVs keep 2025-style names on boxes that moved (e.g. `line17_total_itemized_deductions`
is printed line 18; `line5_tips_received_in_trade_or_business` is printed line 7). List the boxes in page / vertical order next to
the form's line list before mapping; a box that only exists in the new layout gets its new value (Schedule 2 line 15, 17d, 19c, 20).

**A 2026 tax-return form keeps the 2025 app name on every box that is the same field (owner, 2026-12-02).** When a Tax Return form is revised to a new IRS year, a box that holds the same line/item as before keeps the exact name the app used for it the year before (the name in the app's layout file - not the CSV name; a wrong or swapped old name is kept too), so the backend keeps filling it; only new boxes, and a box whose line changed meaning, get a new name. Pair boxes by printed line, never by IRS field code (codes shift). Keep each form's layout method, omitted boxes, page set, rect adjustments and `oldName` convention; never draw the IRS draft watermark. Tooling: `us-tax-be/scripts/ty2026` (README step 4).

**A tax-return preview reads the tab's own return (2026-12-01).** Every `form-tax-return-*` preview that a separate return (an MFS leg, a dependent's own return) can show takes `taxReturnId = input<number | undefined>()`, reads `computationForReturn(id)` when it is set (else `computation()`), and the shell passes `[taxReturnId]="activeTabTaxReturnId()"`. Reading `computation()` directly shows the household's primary return on the spouse's tab.

**A figured form whose columns hold only some lines keeps the whole form as JSON (2026-12-01, V613).** Save `form_json` with `OutputFormJson.write` and read it back first in `load` (columns as the fallback), or a reopened return shows those lines blank. Add the model to `OutputFormJsonTest` - it fails when a field doesn't round-trip.

**Blanks that stop the return live in `RequiredBlanks` (2026-12-13, owner 2026-12-12, N-32 items 11 and 12).** A blank filing status, an unanswered Form 1040 digital asset question, a missing mailing address, a third-party designee Yes with an empty name / phone / 5-digit number, and a Form W-2 with no employee SSN on a joint return (`JointW2EmployeeSsn`) are blocking flags that cannot be overridden. Rules that follow: (1) a new "this blank stops the return" check goes into `RequiredBlanks` (one call site in `TaxReturnComputeService`), with its code in `NonOverrideableFlags`, a row in the UI's `flag-form-links.ts`, the required mark + `aria-required` on exactly the boxes the check reads, and the same boxes in `personal-requirements.ts` - never a mark without a stop, never a stop without a mark; (2) the message is written with the screen's sidebar name as a LITERAL (the guard tests read the source and cannot follow `ScreenNames.name(...)`), and `RequiredBlanksTest` pins the literal against `ScreenNames`; on the spouse's separate return (`scopedDependentSide` = spouse) it names the spouse's screen; (3) a check must not ask for something no screen can save - the foreign country is left out of the address stop until `pf_address.foreign_country` can hold what the screen sends; a dependent's own return is left out because it has no such screens; (4) one blank, one message - the digital asset stop is not added beside `DIGITAL_ASSET_QUESTION_CONFLICTS_WITH_1099DA`; (5) tests: the shared unit-test stubs answer the digital asset question No (`RequiredBlanksFixture`; a test of the stop sets `answerDigitalAssets = false`), and a unit test that asserts "no blocking flags" states its own filing status and address; in e2e `seedRequiredDob` / `seedRequiredBlanks` fill the blanks only where nothing is saved, a spec that seeds identity by hand calls `seedRequiredBlanks(page, { taxYear })` once per year, and a spec ABOUT one of these screens opts out (`{ digitalAssets: false, filingStatus: false }`).

**Advisory, blocking or can't-override: the sorting test (2026-11-27, owner-approved review of all 1,004 flag sites).** Ask *if the user ignores this message and files, is the return wrong?* **No** - the return is right as computed (an explanation, a confirmed figure, a carryforward note, an option, an adjustment the app already made) -> advisory. **Probably, but the user may know better** (a statement maybe not entered yet, a default that may be wrong) -> blocking, overridable. **Certainly** - a figure the app knows is wrong or skipped (a sale or amount dropped, a cap not applied, an unsupported case), a required IRS answer missing, or answers that contradict each other -> blocking and in `NonOverrideableFlags`. Two limits found in the review: a message that **can't clear** (it fires again after the user puts the amount where it belongs - e.g. the 1042-S income note) stays advisory, or every correct return would need the override; and a "can't override" message must name its screen ("Open the X form" / "on the X form") with a literal code (`NonOverrideableFlagMessagesTest`). The table of every change and every rejection is `C:/us-tax/flag-severity-review.md`.

**A separate-return leg's results are saved under the leg (2026-11-11).** `compute/{taxReturnId}` saves a non-primary return through `TaxReturnDataService.saveComputationForReturn`, which points `OutputAnchorResolver` at that return for the sweep - so output mappers keep resolving their row through the anchor, never by uid alone, or a leg save would write the primary's rows. Next year's carry-overs from a separate return read those rows by the leg's tax_return_id.

**Every tax_return_v2 lookup by return kind names the tax year (2026-11-11).** `"uid = ?1 and returnKind = ?2"` alone finds any year's return - it made a household that filed separately for 2024 get its 2024 pair back for 2025. Add `and taxYear = ?n` with `CurrentContext.taxYear()` (or the prior year, for a bridge). `TaxReturnV2YearScopedQueriesTest` fails on a new one without it.

**TIMESTAMPTZ columns default to NOW(), never (NOW() AT TIME ZONE 'UTC') (V467, 2026-11-11).** The second is a timestamp without time zone, read back in the session's zone - hours off in any non-UTC session. The same goes for a trigger assigning updated_at. `TimestamptzDefaultMigrationTest` refuses it in migrations after V467, so copying an older table's DDL or a V70-style trigger brings the test, not the bug. **A check driven only by answers no screen saves is dead code - remove it with its flags and links** rather than keep it "for later" (V454 removed the QBI / income adjustments upload questions; their blocks survived until 2026-11-11 and only unit tests that seeded the keys could reach them).

**A dependent's number may be an ATIN; a filer's never is (2026-11-11).** An ATIN (9xx-93-xxxx, Form W-7A) is issued only for a child placed for adoption, so the Dependent screen, the dependents API and the dependent prefill accept SSN / ITIN / ATIN (`TinValidator.isValidDependentTin`, `ssnOrItinError(v, whose, allowAtin)`), while every filer / spouse field keeps SSN / ITIN. **A blocking (non-overrideable) message must name the screen to fix it on** - "Open the X form" or "on the X form / screen" - `NonOverrideableFlagMessagesTest` checks both shapes; build the message with its literal code so the lint can find it.

**★ Notary profit is neither self-employment earnings nor EIC earned income; what round 2 pinned in the dependency, credit-ordering, PFIC, BBA, health-insurance, IRA and charity corners (round-2 QA, sc_00381-00390, 2026-10-16; one engine fix).** (1) A notary public's net profit stays on Schedule C (income, and QBI) but comes off Schedule SE line 3 ("Exempt—Notary"; with no other SE income no Schedule SE at all) and out of EIC earned income - 2025 1040 instructions, EIC Worksheet B: Part 1 line 1a is Schedule SE line 3, and Part 2 says *"Don't include on these lines … any net profit from services performed as a notary public"*; the compute removed it from the SE base but kept it in the EIC base (an all-notary 16,500 got EIC 197) - fix fa03a3b4. Also pinned (no engine change): the four Schedule 1-A deductions are open to itemizers and come off before the QBI income limit (Form 8995 line 11 = 11a − 12e − 13b); a parent claimed under a multiple support agreement earns the 500 credit but is not a head-of-household qualifying person (1040 instructions, Test 1: *"except under a multiple support agreement"*; no app field - A84); a non-parent may claim a child the parent does not claim only with an AGI HIGHER than the parent's - equal is not enough (no tiebreaker inputs - A85); a Form 8332 release moves only the dependency / CTC / ODC / ACTC, and the nonrefundable CTC is limited to the tax left after Schedule 3 line 2 (Credit Limit Worksheet A); a section 1291 excess distribution is allocated per DAY of the holding period (2024 has 366), there is none in the first year of the holding period, and a distribution up to 125% of the prior average is a nonexcess dividend on line 3b (a PFIC's dividends are never qualified); a Form 8978 line 14 belongs to the year the Forms 8986 were furnished, a positive amount goes on line 16 box 3 and a negative one on Schedule 3 line 6l (capped at line 18, the excess to Schedule 2 line 17z - not implemented, B53); Pub. 974 allows the Iterative or the Simplified method for SEHI beside a PTC (any method keeping deduction + credit ≤ the premium), so only method-free figures are graded, and where the credit is zero there is no circularity; SEHI excludes any month or part of a month of employer-plan eligibility; Pub. 590-A Appendix B fixes the IRA phase-out MAGI with benefits taxed as if there were no IRA deduction, then refigures line 6b with the deduction; the 60% cash ceiling sits on AGI (no QBI deduction in it) and a SEP moves both the base and QBI; whole-dollar vs cents Schedule SE arithmetic is a convention, not a rule. Round-1 Lasser slips corrected: 21.5 -> 2.6/1.12, 21.7 -> 2.3, 21.12/1.6 -> 2.7/25.2/25.5-25.7, "30.x" -> none, "11.x" -> 12.13, 21.13 -> 13.2/25.13, 8.4 -> 9.4/34.3, 14.17 -> 18.17/18.18, 45.4 -> 45.3; round 1 also missed sc_00390's EIC (refund 168 -> 457).

**★ An RRB‑1099‑R box 3 cost does not make box 4 tax‑free by itself; what round 2 pinned in the NIIT, Social Security, estimated‑tax and Schedule 1‑A corners (round-2 QA, sc_00371-00380, 2026-10-16; one engine fix).** (1) RRB‑1099‑R box 4 (NSSEB + tier 2) is fully taxable until a Simplified Method / General Rule worksheet figures its tax‑free part — box 3 prints the TOTAL employee contributions every year (Pub. 575 (2025): *"It may be partly taxable and partly tax free or fully taxable. If you determine you are eligible to compute a tax-free part … use the latest reported employee contribution amount shown in box 3 as the cost"*); the compute dropped all of box 4 whenever box 3 was typed - fix 51779d92 (e2e GAP A4.3 updated). Table 1 is read at the age **at the annuity starting date**, and prior tax‑free recovery caps line 8 without shrinking line 4. Also pinned (no engine change): Form 8960 line 9a is only investment interest *"deducted on Schedule A"* (none for a standard‑deduction filer), line 9b shares out the state INCOME tax actually deducted - the instructions' illustrated method is line 8 ÷ AGI - and *"Sales taxes aren't deductible in computing NII"* (line 9b is still typed and ungated, outstanding B48); NIIT MAGI adds back Form 2555 line 42 only, never the housing exclusion, and MAGI exactly at the threshold is not over it; the Social Security worksheet's line 4 is Form 1040 line 2a, i.e. tax‑exempt interest NET of the amortized premium (1099‑INT box 13); withholding counts in equal parts on the four due dates (late withholding reaches back), while an estimate counts on its date and is applied to the oldest shortfall first; the retirement waiver (§6654(e)(3)(B)) is REQUESTED on Form 2210 Part II box A and decided by the IRS - age 62 at the retirement date, not at year end; the required annual payment is the smaller of 90% of 2025 and 100%/110% of 2024; Schedule 1‑A caps (tips 25,000, overtime 25,000 joint, car loan 10,000) are per RETURN, not per spouse, and the joint thresholds (300,000 / 300,000 / 200,000 / 150,000) apply; the tips figure may be the Forms 4070 total when box 7 stops at the wage base; qualified overtime is only the FLSA half (pay over time‑and‑a‑half never qualifies); a used vehicle is not an applicable passenger vehicle; the senior line 35 is figured once and taken by each eligible spouse. Round-1 Lasser slips corrected: 28.2 -> 28.3, "36.x" -> 36.1/36.4, 27.2 -> 27.1.

**★ Schedule K-1 portfolio interest is interest income; what round 2 pinned in the COD, charitable, mortgage, gambling and NIIT corners (round-2 QA, sc_00361-00370, 2026-10-16; one engine fix).** (1) K-1 interest - Form 1065 box 5, Form 1120-S box 4, Form 1041 box 1 - goes on Schedule B and Form 1040 line 2b (Shareholder's Instructions for Schedule K-1 (Form 1120-S) (2025), Box 4: *"Report interest income on Form 1040 or 1040-SR, line 2b"*) and is net investment income whatever the owner's participation (portfolio income *"isn't subject to the passive activity limitations"*); the compute never read the fields - fix 239c53a8 (dividends / royalties / portfolio gains still open, outstanding B46). Also pinned (no engine change): the QPRI exclusion applies only to the canceled amount over the non-QPRI part of the loan, and refinanced debt is QPRI only up to the old principal (Pub. 4681, ordering rule; A75); a gift loan between individuals of 100,000 or less imputes no more than the borrower's net investment income, and NII of 1,000 or less is zero (section 7872(d)(1)); the 2025 blended annual rate is 4.22% (Rev. Rul. 2025-13); for 2018-2025 a professional gambler's expenses are "losses from wagering transactions" and with the wagers are allowed only up to the winnings - no Schedule C loss (section 165(d) as it read for 2025; the 90% rule starts in 2026); a QCC is limited to 50% of AGI minus the gifts deducted in Pub. 526 steps 1-5 and carries 15 years, while the same land given outright is 30% capital-gain property; a bargain sale splits the basis by FMV, so a sale at the basis still gains (Pub. 544), and the gift part of short-term property is deductible only at its share of the basis (Pub. 526 Step 3); Pub. 936 Table 1 gives old and new mortgage debt ONE limit (line 9 = the larger of the pre-2017 debt and 750,000), and pre-2017 debt over 1,000,000 is prorated; a medical improvement counts at its cost less the value it adds - none when the value added equals the cost (Worksheet A "more than or equal to") - while ramps, doorways, porch lifts and grab bars count in full (Pub. 502); a short-term gain on investment property is Form 4952 line 4f investment income without any election, so line 4g can hold only lines 4b + 4e; a passive owner's S-corporation income and a passive partner's gain on selling the interest are NII, and NIIT is 3.8% of the SMALLER of NII and the MAGI excess; line 5c (section 1411(c)(4)) is only for a partner who materially participated. Round-1 Lasser slips corrected: 11.8 -> 12.8, 4.31 -> 5.31, 11.3 -> 12.3, 14.12 -> 18.10/18.17, 14.6 -> 18.8, 15.2 -> 17.2, 17.10 -> 15.13, 15.10 -> 17.9, 28.2 -> 28.3; round 1 also omitted Form 8959 (sc_00366) and used a placeholder AFR (sc_00362).

**★ Schedule 8812 line 22 reads Schedule 2 lines 5, 6 and 13; church-employee ½-SE is not the business's for QBI; what round 2 pinned in the credit, SE and recapture corners (round-2 QA, sc_00351-00360, 2026-10-16; two engine fixes).** (1) Part II-B line 22 is *"the total of the amounts from Schedule 1 (Form 1040), line 15; Schedule 2 (Form 1040), line 5; Schedule 2 (Form 1040), line 6; and Schedule 2 (Form 1040), line 13"* - the half-SE deduction, Form 4137's tax on unreported tips, Form 8919 and the uncollected tax on tips / group-term life. Each Schedule 2 term was read one line off (6, 13 and 11), so Form 4137 never counted and Additional Medicare Tax - which reaches LINE 21 through the Additional Medicare Tax and RRTA Tax Worksheet - counted twice; fix ba8faade. (2) Church employee income (Schedule SE 5a/5b) is W-2 wages, not a trade or business: only the trades' share of line 6 (line 4c / line 6) of the ½-SE deduction is attributable to them for QBI (i8995: *"all items that are attributable to the trade or business ... deductible part of self-employment tax"*; QBI excludes *"Wage income"*), and none when line 4c was zeroed under the $400 church exception; fix 880103b4 (QBI only - the SE retirement / health ceilings still net the whole ½-SE, outstanding B43). Also pinned (no engine change): the line 4c $400 test applies to the non-church SE income alone (*"If less than $400 and you had church employee income, enter -0- and continue"*); the Form 5695 line 14 worksheet subtracts the Part II credit (line 32) first, and a 2024 carryforward (line 12) is added to the 2025 credit before the limit; the Form 8863 line 7 refundable bar needs all of 1(a/b/c), 2 and 3 - 24 is not *"under age 24"* and a joint return is never barred; Schedule 8812 Credit Limit Worksheet A subtracts Schedule 3 lines 1-4 before the CTC, so other credits push the CTC into the ACTC where line 16b caps it at 1,700 a child; the farm optional method replaces only line 1a (*"Skip lines 1a and 1b if you use the farm optional method"*) while a Schedule C stays on line 2, and the EIC counts Schedule SE line 3 + 4b - line 13 (EIC Worksheet B); non-listed §179 recapture is the deduction less Table A-1 MACRS INCLUDING the recapture year at its business-use % (Pub. 946 ch. 2), listed-property §280F(b)(2) recapture uses ADS for the PRIOR years only and the drop year is depreciated with ADS x business use (ch. 5; Lasser 43.10), both reported as Schedule C other income; the refund worksheet's line 2 is all of 2024 line 5d (income + real-estate + personal-property taxes) less 5e, and line 6 adds 1,950 (single/HOH) for age or blindness; §108(b) attribute reduction comes AFTER the year's tax - a capital loss carryover first gives its 2025 deduction, then what is left is cut (Pub. 4681; Form 982 line 9). Round-1 slips corrected: Lasser 25.16-25.17 -> 25.15, 45.4 -> 45.5, 43.9 -> 42.3, 11.5 -> 12.5, 11.8 -> 12.8; sc_00354/00355 omitted the EIC, sc_00358 the drop-year ADS deduction.

**★ Code-J Roth earnings carry the 10%; the Form 1116 high-tax kickout reads the per-type tax columns; what round 2 pinned in the IRA and foreign corners (round-2 QA, sc_00341-00350, 2026-10-16; two engine fixes).** (1) The taxable part of an early Roth IRA distribution (Form 1099-R code J, Form 8606 line 25c) is on Form 5329 line 1 - 2025 Instructions for Form 5329, line 1: *"you only need to include the amount from line 25c of your 2025 Form 8606 on line 1 of this form"*. The engine's 10% base took codes 1 and S only; fix a5b15d42 adds the code-J share of line 25c (a mixed J/T year takes the J share; an unused line-2 exception reduces it). The five-year conversion RECAPTURE amount (conversions "in 2021 through 2025", allocated contributions first, then conversions first-in first-out, taxable part first) is also line 1 although never income - not derived (no conversion-year input; outstanding A69). (2) Passive income taxed above 37% after allocation of expenses is general category ("HTKO"; i1116) and is limited apart from low-taxed passive income; isHighTaxedPassiveCountry read only the legacy foreignTaxesPaidUsd, so a country entered by withholding type (columns q-t) was never kicked out - fix 8ae3da1e uses column (u) as line 8 does. Also pinned (no engine change): a code-4 beneficiary distribution owes no 10% at any age, but a surviving spouse who TREATED the IRA as his own gets code 1 and the 10% (Pub. 590-B); the SEPP exception (02) covers only the series' payments, and from an employer plan only after separation from service (i5329); one IRA-to-IRA rollover per 1-year period counted from RECEIPT of the first distribution, plan-to-IRA rollovers unlimited (Pub. 590-A); the no-Form-1116 election applies at exactly 300 ("aren't more than $300") and removes the LIMITATION, not just the form - 301 brings Form 1116 and its limit back; Form 2555 line 30 caps the EXPENSES at the Notice 2025-16 location limit (Abu Dhabi 49,687), the base 20,800 comes off after, and line 41 limits the FEIE to foreign earned income less the housing exclusion; Form 1116 line 12 removes foreign tax x excluded / total foreign earned income, and what survives is still limited by line 21; Schedule 8812 line 18a for a filer not taking the EIC is the Earned Income Worksheet - wages + Schedule C profit or LOSS - the half-SE deduction. Not modelled: the Form 1116 foreign-qualified-dividend adjustment (x 0.4054 on line 1a, Worksheet for Line 18 x 0.5946) and its exception (QDCG line 5 <= 197,300 single AND foreign QD + CGD < 20,000) - outstanding B39. Round-1 Lasser slips corrected: 8.14 -> 9.12/9.15, 8.12 -> 9.12/8.13, 8.24 -> 9.25, 8.10 -> 9.10, 36.14/36.15 do not exist (36.13).

**★ An installment sale's Form 4797 Part III figures only the recapture; what round 2 pinned in the capital-gain and AMT corners (round-2 QA, sc_00331-00340, 2026-10-16; one engine fix).** (1) §453(i): the section 1245/1250 recapture of an installment sale is ordinary income in the YEAR OF SALE even with no payment received, and is added to basis on Form 6252 line 12 so only the rest of the gain is spread - 2025 Instructions for Form 6252, line 12: *"Enter it on line 12 of Form 6252 and also on line 13 of Form 4797. Don't enter any gain for this property on line 32 of Form 4797."* The engine also routed the Part III remainder (line 32) to Schedule D while Form 6252 line 24 reported its installment share; fix 09bd4733 drops the §1231 remainder of a Part III slot whose date acquired and date sold match a Form 6252 entry (outstanding B37). Line 14 zero or less: *"Don't file Form 6252"* - a gain at or below the depreciation is all recapture. Also pinned (no engine change): §1202 - stock acquired 09/27/2010 gets 75%, 09/28/2010 100%; the included quarter of a 75% exclusion is 28% rate gain (Schedule D line 18 = 1/3 of the exclusion) taxed at ordinary rates up to the 28% ceiling, and 7% of the exclusion is Form 6251 line 2h (A66); §1259 - a short sale against the box is a constructive sale on the short-sale date unless closed by the 30th day after year end and the position then held 60 days unhedged (Pub. 550), and the gain's term ends on that date (Lasser 30.5 Example 1); the AMT exemption is in full at AMTI exactly 626,350 and zero (never negative) from 978,750 (single); Form 6251 Part III measures the 0/15/20% bands from the REGULAR worksheet's line 5 (lines 20/27), so a filer with no regular ordinary income keeps the whole 0% band in the AMT; ISO shares sold in a later year - line 2k = AMT gain minus regular gain, Part III uses the gain as refigured for the AMT, and an AMT capital loss is limited to 3,000 separately (i6251 line 2k example; A68); the AMT foreign tax credit has its own Form 1116 - line 18 = Form 6251 line 4, line 20 = line 7, numerator without the standard-deduction apportionment unless the simplified limitation election is made; the ATNOLD (line 2f) is 90% of AMTI before it, independent of the regular NOL's 80% (which line 2e adds back); a backdoor Roth is pro-rated on the December 31 value of all traditional IRAs, and a direct rollover to a 401(k) is neither in line 6 nor line 7 (B38); the 10% early-distribution tax reaches only the amount includible in income (Form 5329 line 1) - the NUA of a lump sum escapes it, and without a lump sum the NUA from employer money is taxable. Round-1 slips: the rate schedule used where the Tax Table applies under 100,000 (sc_00333, sc_00335).

**★ Four engine fixes and what round 2 pinned (round-2 QA, sc_00321-00330, 2026-10-16).** (1) A net Social Security repayment (negative box 5) of **$3,000 or less is not deductible** - Pub. 915 (2025): *"If the figure is $3,000 or less, it is a miscellaneous itemized deduction and can no longer be deducted"*; fix f61246ac stops the Schedule A line 16 auto-add at or below 3,000 (it now applies only above 3,000) and the advisory fires whether or not the filer itemizes, without the Form 1040-X pointer. Above 3,000 the tax is the smaller of the Schedule A line 16 deduction (only the part included in an earlier year's income) and the section 1341 credit on Schedule 3 line 13b (Pub. 915 methods 1/2) - the engine takes method 1 with the whole figure unless a credit is typed (outstanding A63, B34). (2) The **mid-quarter convention is mandatory**, not advisory, when more than 40% of a person's year's MACRS basis (before any special allowance, after section 179, real property excluded) is placed in service in Oct-Dec (2025 Form 4562 instructions); exactly 40% stays half-year. Fix afba1fb5 switches that person's 2025 5- and 7-year 200% DB assets to mid-quarter in loadPersonalForms (the filer's entry kept as conventionEntered for the advisory); other classes keep the typed convention (B35). (3) **Section 280A(g)**: a home rented fewer than 15 days (1-14 fair-rental days, a residence under 280A(d)(1)) is not on Schedule E - no income, no rental expense (Pub. 527 ch. 5); fix 7d9a7342. 15 days reports all the rent with expenses divided by days used. (4) **Corrective distributions are not pensions**: non-IRA Forms 1099-R coded 8 or P are kept off lines 5a/5b (2025 Form 1040 instructions, lines 5a/5b: *"report them on line 1h"*); code 8 reaches line 1h, code P is the prior year's income (Pub. 525); fix 6d88bb69. Also pinned (no engine change): Form 1099-PATR patronage dividends on Schedule F line 3a, only the farm-supply part on 3b (personal-use purchases on 3a only), per-unit retains included, box 4 on line 25b; Form 8962 Part V on Pub. 974's worked example (line 24 7,021 vs 5,481, repayment 1,402 vs 2,942); a decedent's standard deduction is never prorated, IRD (wages unpaid at death, Form 1099-MISC box 3 to the estate) stays off the final return, and the age-65 amounts depend on age AT DEATH (65 on the day before the 65th birthday) - the engine has no date-of-death input (A64); Schedule C line 36 is purchases less personal withdrawals and less purchase returns; a designated Roth (code AA) excess deferral is not added on line 1h; unrecaptured section 1250 gain is taxed at ordinary rates up to 197,300 and at 25% only above it, and it is stacked below the 28% collectibles gain (Schedule D Tax Worksheet lines 21, 39, 42).

**★ Round-2 QA sc_00311-00320 rules pinned (2026-10-15; no engine change).** Form 4868 line 5 is line 33 *excluding* Schedule 3 line 10 and line 6 floors at 0; the extension payment is credited once, on Schedule 3 line 10 -> 1040 line 31. Section 121(c): the reduced limit is the shortest of the residence, ownership and since-last-exclusion periods / 730 days x 250,000 (Pub. 523 Worksheet 1 Section B) - the engine takes it as a typed cap (outstanding A59); a home held from 09/01/2024 to 09/01/2025 is short-term. QTP: AQEE = qualified expenses - tax-free assistance - the expenses used for the AOTC/LLC; taxable earnings = box 2 - box 2 x AQEE / box 1; the 10% (Form 5329 Part II) excepts what is taxable only because of the credit or a scholarship (the engine has no QTP field for Part II - A58). Foreclosure (Pub. 4681 Table 1-1): nonrecourse realizes the whole debt, no COD; recourse realizes the smaller of (debt - amount still owed) and FMV, the excess is ordinary COD. QOF: only gain realized within the 180 days before the investment can be deferred, chosen by character, never more than the gain (engine trusts code-Z rows - B32). Installment notes: later-year line 20 = 0; a sold note's basis = unpaid balance x (1 - gross profit %), gain keeps the original sale's character. ABLE: a beneficiary's own contributions count on Form 8880 line 1 and ALL ABLE distributions in the testing period go on line 4 (the engine imports 1099-R, not 1099-QA - B33). Form 1099-CAP: report a gain, never a loss (Pub. 550: enter nothing). Life policy sale (Lasser 12.20): basis = all premiums; ordinary up to the inside buildup (surrender value - premiums), capital above; a term-policy loss is personal. QLAC: its value is left out of the RMD base until it fails (Instructions for Form 1098-Q); Part IX taxes only a shortfall (25%, 10% if corrected in the window).

**★ Form 8615 Line 5 Worksheet #1; what the §931 exclusion does to the rest of the return; Form 8888 splits line 35a (round-2 QA, sc_00301-00310, 2026-10-16; one engine fix).** (1) Form 8615 line 5 carries only the part of the child's qualified dividends / net capital gain left after the 2,700 on line 2 is charged against them pro rata - 2025 Instructions for Form 8615, Line 5 Worksheet #1 (*"Use this worksheet only if line 2 of the child's Form 8615 is $2,700 and lines 3 and 5 are the same amount"*): QD on line 5 = QD - 2,700 x (QD / line 1), ratio rounded to at least three places; the rest stays on line 14 at the child's own rate. We put all of it on line 5 (min(line 5, QD + NCG)); fix d455da7c applies Worksheet #1 and keeps the old path for Worksheets #2/#3 (outstanding B30). (2) A bona fide resident of American Samoa excludes Samoa-source income by NOT reporting it (Form 4563 is a disclosure); U.S. Government wages are never excludable; the standard deduction (incl. the 65+ amount) is multiplied by U.S.-taxed gross income / all gross income (Pub. 570 ch. 4) but the Schedule 1-A senior deduction is not - it is phased out on a MAGI that includes the excluded income and then taken in full. (3) Form 8888 line 5 must equal line 35a (line 34 less line 36), not line 34. Also pinned (no engine change): Form 8828 line 23 = smaller of half the gain and subsidy x holding % x income % (line 18 = excess / 5,000 below 5,000; line 17 zero stops it); Form 2210-F one January 15 installment of min(0.667 x line 6, 2024 tax); the QBI deduction reduces neither Form 8960 NII nor MAGI and stays subtracted in 2025 Form 6251 (line 1b; line 2a adds back only 12e or Schedule A line 7); the §172 80% base excludes the QBI deduction while Form 8995 line 11 starts after the NOL; Form 6251 line 2a = the SALT deducted after the phase-down; taxable social security is in the Schedule 1-A MAGI. Not modelled: Form 8938's year-end value (outstanding A57 - the engine tests the maximum against the year-end threshold); Form 8828 line 15 is typed (B31).

**★ HSA excess carried from an earlier year; Form 8379 off-container; what round 2 found the app cannot express (round-2 QA, sc_00291-00300, 2026-10-16; one engine fix + one robustness fix).** (1) Form 5329 Part VII: a prior-year excess HSA contribution absorbed by this year's unused room (line 43 = Form 8889 line 12 - line 2) is not only untaxed but DEDUCTIBLE this year - 2025 Instructions for Form 5329, line 43: *"Also include on your 2025 Form 8889, line 13, the smaller of: Form 5329, line 43; or The excess, if any, of Form 5329, line 42, over Form 5329, line 44"* (Pub. 969, Deducting an excess contribution in a later year) - fix 0e471afe adds it to line 13 in computeForm8889; line 46 = line 42 - (line 43 + line 44) now also subtracts line 44 (Form 8889 line 16). (2) computeForm8379 now reads the tax year null-safely like every other builder (c85ea385) - a return with an injured-spouse claim threw outside the CDI container, so Form 8379 had no end-to-end pin. Also pinned (no engine change): Form 8824 line 20 = smaller of boot and realized gain, not below zero, and only NET debt relief is boot; Form 6781 splits 40/60 before Schedule D netting; the general business credit's 38(c) floor is the tentative minimum tax even when no AMT is owed (Form 3800 line 14 = Form 6251 line 9); Form 2210 Schedule AI period (c) ends August 31 and an annualized installment never exceeds the regular one plus unused regular amounts; OBBBA 100% bonus is for property ACQUIRED after January 19, 2025 (Jan 19 itself is 40%); Form 4137 line 8 adds the social security wages of ALL the filer's W-2s; Form 8379 line 15 halves the BASIC standard deduction (31,500 for 2025 - the Rev. 11-2024 instructions still print 30,000); Form 8611 line 4 is .333 through year 11 and .267 in year 12; the Form 8283 appraisal line is MORE than 5,000 per item or group of similar items (across donees), never for listed securities. Not modelled (outstanding A54-A56): an HSA excess withdrawn by the due date; an asset's acquisition (binding-contract) date; a Form 8283 property category for grouping similar items.

**★ Home office for a standard-deduction filer; Form 8814 in the parent's EIC test; carryovers limited with the current year (round-2 QA, sc_00281-00290, 2026-10-16; two engine fixes).** (1) Form 8829: a filer who takes the STANDARD deduction puts the business part of mortgage interest and real estate taxes on lines 16/17 (operating tier, limited by line 15, excess carried on line 43), not lines 10/11 (2025 Instructions for Form 8829, lines 9-11, 16, 17; Lasser 40.15's example) - fix 9f4d39d8 re-runs prepare() once with HOME_OFFICE_STANDARD_DEDUCTION when the first pass took the standard deduction and an office has line 10/11 amounts. A prior-year operating carryover (line 25) is limited AGAIN together with the year's expenses. (2) Pub. 596 Worksheet 1 line 4: the amount a parent reports from Form 8814 (Schedule 1 line 8z) is the parent's EIC investment income - fix 98f9bd0c (FORM8814_LINE12_FOR_EIC); only line 12 counts, not the child's whole income (11,900 <= 11,950 keeps the EIC). Also pinned (no engine change): a 2024 foreign tax carryover joins Form 1116 line 10 and is capped with the 2025 tax by the 2025 limit, the standard deduction apportioned on line 3a; the capital loss carryover worksheet starts from line 15 as a NEGATIVE number - a 3,000 deduction that only deepened a negative taxable income is not used and carries over; the prior-year minimum tax credit stops at the tentative minimum tax, measured after the other nonrefundable credits (Form 8801 line 22); Schedule H: "2,800 or more" (exactly 2,800 is taxed, on all of it), an under-18 student is out of the 2,800 test but FUTA's line 15 has no under-18 exclusion; Form 4835 crop-share rent is not SE income, material participation makes it Schedule F; a crop share is income when converted to money; with equal incomes MFS brackets cost nothing, so a large medical floor can make separate returns win. Not modelled (outstanding A50-A53): the clergy smallest-of limit and line-1h excess allowance; the CRP exclusion's timing test; Schedule H per-employee tests.

**★ Carryovers keep their limits and come back in order; two engine fixes (round-2 QA, sc_00271-00280, 2026-10-16).** (1) A prior-year
charitable carryover is Schedule A input however it arrives (legacy single field, per-category fields, bridge import) - fix b976ed48; it keeps
its category: a 30% capital-gain-property carryover is limited to the smaller of 30% of AGI or 50% of AGI minus this year's 60%-limit cash
(Pub. 526 step 4, Carryovers Example 2), current-year gifts first. (2) A loss suspended by the at-risk rules is a deduction of the activity in
the next year (465(a)(2)); the activity's own income absorbs it before any at-risk loss arises, so the release headroom of an at-risk-tracked
rental/4835 activity is amount at risk + net (fix 087c7405); what is left of the income then releases the 469 prior-year unallowed loss. A
blank amount at risk still gives no headroom (outstanding B22). Also pinned (no other engine change): MFS AMTI over 900,350 adds 25% of the
excess, at most 68,500 (6251 line 4); a building placed in service before 1999 uses 40-year SL for the AMT (a 1990s building whose 27.5-year
schedule ended gives a NEGATIVE line 2m), none after 1998, and a passive rental's adjustment goes on 2m, not 2l; 1245 recapture = smaller of
gain or depreciation, 1250 straight-line gain is unrecaptured (Sch D line 19) and the Schedule D Tax Worksheet taxes it at ordinary rates up to
the 24% bracket (line 21 = larger of line 18 or line 20) - 25% is a ceiling; the Schedule R limit starts from Form 1040 line 18, which includes
the Form 4972 tax; a post-2017 NOL deduction is limited to 80% of taxable income without the NOL/199A/250 deductions, and Form 6251 adds it
back (2e) and takes the ATNOLD (2f, 90% of AMTI); a 448(c) small business is exempt from 163(j) (no Form 8990, interest in full); the QBI loss
and REIT/PTP loss carryforwards net only against their own component (Form 8995 lines 4 and 8, floored at 0, leftovers on 16/17); 461(l)
limits only the business loss ABOVE 313,000 (single, 2025) - a loss of exactly 313,000 is allowed in full.

**★ Round-2 QA sc_00261-00270 rules pinned (2026-10-15; no engine change).** Form 8863: AOTC and LLC share the 80,000-90,000 (single)
phase-out, line 6/17 = (90,000 - MAGI) / 10,000 to at least three places, nothing at 90,000; the AOTC's refundable 40% (line 8) is taken from
the PHASED-OUT credit. §24(d)(5): a return with Form 2555 gets no ACTC (line 19 still applies; the FEITW taxes the rest at the stacked rate).
Income needs no information return: no-1099-DIV dividends keep their qualified status, a canceled debt under $600 is line 8c, a sale with no
1099-B is Form 8949 box C/F. HSA: one family limit (8,550) for spouses, divided as they agree on each line 6; the 1,000 catch-up only raises
the owner's own limit - a catch-up put in the other spouse's HSA is excess (6%). Seller-financed interest received needs Schedule B at any
amount; interest paid to an individual seller is Schedule A line 8b (we hold one 8a amount - outstanding A48). EIC: investment income
"11,950 or less" (exactly 11,950 allowed) and it includes tax-exempt interest (Pub. 596 Worksheet 1 line 2). Roth: Worksheet 2-1 adds the
traditional IRA deduction back to AGI; Worksheet 2-2 line 11 caps the reduced limit at 7,000 minus other IRA contributions. Form 8814: one form
per child - the 2,700 base and the 1,350 / 10% tax apply per child. 402(g): the 11,250 catch-up is for ages 60-63 AT YEAR END (a 12/31
birthday at 60 is in, at 64 out). Dependent standard deduction: a taxable scholarship (Schedule 1 line 8r) is earned income.

**★ Form 1098 box 4 is a line 8z recovery, never a cut to line 8a (round-2 QA, sc_00251-00260, 2026-10-15).** A refund of mortgage interest
overpaid in an EARLIER year (Form 1098 box 4) is not subtracted from this year's interest (Schedule A instructions line 8a; Pub. 525 "Mortgage
interest refund"); it is other income on Schedule 1 line 8z up to the tax benefit it gave - the lesser of the refund and the amount by which the
earlier year's itemized deductions exceeded its standard deduction (Pub. 525 Standard deduction limit, Example 32; Lasser 12.6), zero if the filer
did not itemize - fix 70dd8573 (the box was stored and never read). Gating mirrors the state-refund worksheet: prior-year itemizing unanswered ->
the full refund; the itemized excess is shared with a taxable line-1 state refund (state refund first; Pub. 525's pro-rata split of the included
total between line 1 and 8z is not modelled - same total). Box 5 (mortgage insurance premiums) stays ignored: the deduction expired after 2021
(line 8d "Reserved"). Also pinned by Hrb2025Sc00251-00260 (no other engine change): a Trade Act SUB-pay repayment is Schedule 1 line 24e at ANY
amount (no $3,000 floor - Lasser 3.5), while a 3,000 repayment of an earlier year's state unemployment gives nothing; cash to a private
non-operating foundation is limited to the smaller of 30% of AGI and 50% of AGI minus gifts to 50% limit organizations; Form 4684 takes $100 per
CASUALTY (items of one casualty share it; line 12 floors at 0) then one 10%-of-AGI floor; the 402(g) deferral limit is per person across all W-2s
(23,500; 31,000 from 50; 34,750 at 60-63) and the excess is line 1h; Form 4137 line 5 removes under-$20 months from the FICA base (still line 1c
income), noncash tips are line 1c only (not 4137, not qualified tips), Schedule 1-A line 4c is the larger of W-2 box 7 and Form 4137 col. (c);
allocated tips (box 8) are line 1c + Form 4137 unless records prove less; Medicaid waiver pay is excludable only for care in the provider's own
home (Notice 2014-7); 1099-R box 6 NUA is not in line 5b and its gain on sale is long-term up to the NUA (Notice 98-24); the Social Security
worksheet line 6 takes Schedule 1 lines 11-20, 23, 25 - the IRA deduction, NOT student loan interest (§86(b)(2)).

**★ General Rule percentage to 3 places; SECURE 2.0 exceptions stop at their dollar limits; elected Medicaid waiver pay is EIC earned
income (round-2 QA, sc_00241-00250, 2026-10-15).** (1) Pub. 939 (Rev. 12-2025) Step 3: the exclusion percentage = investment / expected
return ROUNDED TO THREE DECIMAL PLACES, applied to the first regular payment x payments received this year; Table V is entered at the age
at the birthday NEAREST the annuity starting date (60,000 / (12,000 x 19.2) = .260 -> 3,120 tax-free, not 3,125) - fix 4890f474, both
General Rule paths. (2) Form 5329 line 2 exception 23 (emergency personal expense) is at most 1,000 a year and exception 22 (domestic
abuse victim) at most 10,300 for 2025 (Pub. 590-B; the account-value limbs need a balance we do not hold) - fix 688b7825, IRA and plan
paths, like exception 09's 10,000; exception 19 (birth/adoption) is 5,000 PER birth or adoption, so it is not capped without a count
(outstanding A42). (3) EIC Worksheet A line 1 is Form 1040 line 1z, which includes line 1d (Medicaid waiver pay not on a W-2, incl.
qualified payments the filer elects to include) - fix 3c4c4f08 (sc_00249 B: EIC 4,328 not 1,709); Schedule 8812 already used 1z. Also
pinned by Hrb2025Sc00241-00250 (no other engine change): MFS without Form 8962 box A -> line 24 = 0 and the whole advance is excess,
limited by Table 5's "any other filing status" column (265% -> 1,950, not the single 975; 401 -> no limit); with box A (spousal abandonment)
the credit is figured normally; an ITIN child gives the 500 ODC (nonrefundable) and the parent a SELF-ONLY EIC (Pub. 596 Rule 2), never the
CTC/ACTC; student loan interest is barred to a claimed dependent (the engine bars "can be claimed" - statute "allowable"; the 1040
instructions say "aren't claimed", outstanding B16); attorney fees on 24h/24i stop at the income from the claim (fees = income -> all
deductible); 1099-OID box 11 is line 2a, never netted against box 1, and enters the Social Security worksheet; SS benefits are the NET box 5
and a spouse's negative box 5 offsets on a joint return; W-2 box 12 A/B/M/N are Schedule 2 line 13 tax, not withholding.

**★ A 1099-S real-estate sale is capital detail on its own; after an EIC disallowance the REASON and the DETERMINATION YEAR decide
(round-2 QA, sc_00231-00240, 2026-10-17).** (1) The capital statement gate (`CAPITAL_STATEMENT_UPLOAD_REQUIRED`) counted neither the
1099-S nor its `property1099SDispositions` rows, so a return whose only capital item was a land / second-home / over-the-cap home sale
was blocked - fix (this batch): disposition rows count as manual capital detail, like the section 1033 conversion (sc_00239 D: land
elected out of the installment method -> 40,000 LTCG, owe 3,855). (2) Pub. 596 ch. 5: a math or clerical error never needs Form
8862; any other disallowance does, unless claiming WITHOUT a qualifying child after a child-only disallowance (Exception 1) or Form
8862 was filed since and allowed; reckless disregard bars the EIC for the year of the IRS determination and the next (determined
2024 -> none for 2025), fraud for 10 years from it (determined 2015 -> 2025 is the first year back, with Form 8862). Our EIC form
asks only "previously denied" (outstanding A37). Also pinned by Hrb2025Sc00231-00240 (no other engine change): Form 8814 needs
gross income LESS than 13,500 and line 15's 135 reaches line 16 even when line 6 is 0 (2,700); a dependent incapable of self-care
must live with the filer MORE than half the year for Form 2441 (6 months no, 7 yes), and the care credit comes off the tax before
the CTC/ODC (Credit Limit Worksheet A -> ACTC); the IRA limit is 8,000 if 50 by 12/31 (born 12/31/1975 yes, 01/02/1976 no) and
traditional + Roth share it (the overage is a Roth excess); a pre-2019 alimony decree modified later stays taxable unless the
modification expressly adopts TCJA section 11051 (line 2b = the ORIGINAL date); inmate pay is Schedule 1 line 8u and not EIC
earned income; qualified Medicaid waiver pay is excluded and out of EIC earned income unless elected; the Simplified Method recovers
cost / table number x MONTHS paid this year; the Pub. 915 lump-sum election refigures the earlier-year part with THAT year's income;
the car-loan deduction loses 200 per 1,000 OR PART over 100,000 (100,001 -> 3,800); Form 6252 gross profit is after selling
expenses and the contract price excludes debt the buyer assumes up to basis; the section 1341 credit is the earlier year's tax
decrease from its Tax Table. Open: section 962 deemed-paid credit without the section 78 gross-up (A40).

**★ An optional-method SE base is EIC earned income; a later estimated payment pays the EARLIEST unpaid installment first
(round-2 QA, sc_00224 / sc_00228, 2026-10-16).** (1) EIC Worksheet B line 1a is Schedule SE line 3, which skips the farm lines under
the farm optional method and line 2 under the nonfarm optional method; line 1b adds Schedule SE line 4b. So the elected optional
amount REPLACES the net profit in EIC earned income - fix 609d0c8d (sc_00224: gross farm income 9,000, net 1,000, optional 6,000 ->
EIC 423, not 40; net 5,000, optional 7,240 -> 511, not 339). The farm method needs gross farm income <= 10,860 OR net farm profit
< 7,840 (alternatives) and has no year limit. (2) 2025 Instructions for Form 2210, penalty worksheet line 1b: "Your payments are
applied in the order made first to any underpayment balance in an earlier column until that underpayment is fully paid"
(Example 3) - fix 4826d51b: a later payment pays off earlier underpayments, whose penalty days end on that payment's due date
(sc_00228 D: one 15,700 payment on 01/15/2026 against 1,500 a quarter -> 176, not 253). Line 7's 1,000 test subtracts WITHHOLDING
only (line 6 "Don't include estimated tax payments"), so 991 left to pay can still carry a penalty. Also pinned by
Hrb2025Sc00221-00230 (no other engine change): below the threshold QBI = the smaller of 20% x (net profit - 1/2 SE) and 20% x TI before
QBI (equal at 15,750 of wages for an 80,000 profit); an SSTB keeps the APPLICABLE PERCENTAGE of its QBI and wages inside 197,300-
247,300 and nothing above; a non-SSTB above the threshold is capped at the greater of 50% of W-2 wages or 25% + 2.5% of UBIA, phased
in over the range (Part III); hobby income on line 8j is receipts less cost of goods sold, other hobby costs nothing; a QJV gives each
spouse a Schedule SE with their own wage base and 400 floor; Form 8995 nets QBI across businesses, a negative total -> 0 and a
carryforward; MFS bars SLI and education credits outright, the EIC unless 32(d)(2), never the ODC; a separated spouse who pays the
home is head of household; 4 prior AOTC years or less than half-time leave the lifetime learning credit, no 1098-T leaves nothing.

**★ Each Schedule 3 credit has its OWN limit - not "the tax" (round-2 QA, sc_00201-00210, 2026-10-16; no engine change).** Form
8834 line 6 and Form 8911 line 9 = net regular tax MINUS the tentative minimum tax (Form 6251 line 9) - a 12,000 qualified-EV release
against tax 17,867 / TMT 8,294 is cut to 9,573 and the rest is LOST (8834 instructions, line 7); Form 8912 line 11 = regular tax PLUS
AMT minus earlier credits - no TMT floor - and the credit is also line-2b interest (§54A(f)); Form 8859 line 2 = Form 1040 line 18
less the worksheet's earlier credits (education, CTC, care, saver's ...), the rest carries indefinitely. Form 8911 personal part:
30% of cost, 1,000 per property, main home only (Schedule A line 17). Form 8815: line 7 = expenses / proceeds when smaller; MAGI
(line 9) is figured BEFORE the exclusion; 114,500 single or more stops. Form 8853 line 23 is the LARGER of 420 x days and the costs,
less line-24 reimbursements. Schedule SE: line 9 = 176,100 - W-2 box 3 (never box 1); lines 10 and 11 are rounded separately
(12,000 profit -> 1,374 + 321 = 1,695, not 1,696); the line-4c 400 floor is tested after line 4a is rounded (433 -> 400 -> taxed,
outstanding.md B8). Form 172: a Schedule C loss is an NOL only where AGI itself goes below zero (the standard deduction is added
back). A 1099-K is gross: returns go on Schedule C line 2 and unsold goods stay in ending inventory (Part III line 41). A low
Schedule C profit earns the EIC (earned income = net profit - half SE tax).

**★ Excess social security is WITHHOLDING for the estimated-tax penalty; a per-annuity-stream Simplified Method must not be blocked
(round-2 QA, sc_00197 / sc_00193, 2026-10-15).** (1) 2025 Instructions for Form 2210, line 6: "Include the taxes withheld shown on
... Form 1040 ... line 25d ... Also, Schedule 3 (Form 1040), line 11"; Part III: withheld tax "and excess social security or tier 1
RRTA" is deemed paid one-fourth on each due date; Form 2210-F line 12 says the same. computeForm2210 / computeForm2210F used line 25d
only, so a two-employer filer (48,000 withheld + 5,202 excess SS vs a 50,187 required payment) was charged a 102 penalty - fix
2521fa22 adds Schedule 3 line 11 (withholdingForForm2210) to the de-minimis stop, the annual safe harbor and the per-quarter
withholding. Never treat Schedule 3 line 11 as a refundable credit on Form 2210 line 3 (it is a payment). (2) When
pension-annuity-income carries annuityStreams[] the Simplified Method already runs PER ANNUITY (i1040 lines 5a/5b: "figure the
taxable part of each separately"), but the aggregate-path flags PENSION_SIMPLIFIED_METHOD_INPUTS_MISSING (non-overrideable) and
PENSION_BASIS_RECOVERY_PER_ANNUITY_LIMITATION still fired and 409'd the return - fix 5d7921b8 skips both when streams are present.
Related, pinned by Hrb2025Sc00191-00200 (no other engine change): with 3+ qualifying children Schedule 8812 Part II-B (payroll tax
withheld less EIC) applies when line 16b is 5,100 OR MORE; several rentals are one passive pool (Form 8582 line 10 income absorbs a
loss even with no allowance); excess SS counts each EMPLOYER (EIN, not W-2) at most 10,918.20 and one employer's over-collection is
not creditable; the 15%/20% line is TI 533,400 single and a short-term gain is still NII; a gain in provisional income makes 85
cents of benefits taxable per dollar while benefits phase in; the QBI limit is 20% of (TI before QBI - net capital gain);
Schedule 1-A takes the $100-per-$1,000 reduction from EACH of the tips and overtime parts, each floored at 0; a disability
pension before minimum retirement age is line 1h and EIC earned income, and nontaxable SSDI is Schedule R line 13a. **Open (owner,
no fields added):** the app's pension form has no per-annuity (stream) inputs; line-1h disability pay is not carried into EIC
earned income automatically (the EIC form's "other earned income" must be typed).

**★ The MFS rental special allowance needs living apart ALL year - the last-6-months answer is not enough (round-2 QA, sc_00185,
2026-10-15).** IRC §469(i)(5)(B) ("unless the taxpayer lives apart from his spouse at all times during the taxable year"); 2025
Instructions for Form 8582, Part II caution ("If your filing status is married filing separately and you lived with your spouse at
any time during the year, you are not eligible for the special allowances") and line 8 ($12,500 "if ... you and your spouse lived
apart at all times during the year"). The engine keyed the $12,500 / $50,000 MFS allowance on the filing-status answer
mfsOrHohLivedApartOrLegallySeparated, which is the LAST-6-MONTHS / legally-separated test (EIC, HOH, 1040 page-1 box), so an MFS
filer whose spouse moved out on 05/15 deducted a 10,000 rental loss. Fix e1a06bef reads the ENTIRE-year residence fact on the
Social Security form (livedApartFromSpouseEntireTaxYear - the same answer line 6d and the MFS IRA phase-out read); no answer -> $0.
Do not reuse the 6-month flag for any "at all times during the year" rule. Related, pinned by Hrb2025Sc00181-00190 (no other
engine change): the EIC separated-spouse rule has two prongs (apart July 1 - December 31, or a written separation agreement + not
in the same household at year end); the MFS care-credit exception (§21(e)(4)) also needs over half the home's cost, and those facts
make the filer HOH; a pension is in NIIT MAGI but not NII, MFS threshold 125,000 (MAGI exactly 125,000 -> 0); MFS cannot take the
Form 8815 exclusion (a QTP contribution is a qualified expense on a joint return); the MFS QDCG 20% line is 300,000; the MFS
Form 2210 110% line is 2024 AGI MORE than 75,000; a spouse who died during 2025 allows MFJ, one who died in 2024 with no child
leaves you single; a custodial parent who released the child on Form 8332 is still HOH, a dependent parent need not live with you.
**Open (owner, no fields added):** no spouse date-of-death input; no community-property (Form 8958) split for MFS.

**★ Taxable alimony under a pre-2019 instrument is IRA COMPENSATION (round-2 QA, sc_00171, 2026-10-15).** IRC §219(f)(1);
Pub. 590-A (2025) "Alimony and separate maintenance. For IRA purposes, compensation includes any taxable alimony ... only with
respect to divorce or separation instruments executed on or before December 31, 2018"; interest is NOT compensation.
computeIraCompensation read W-2 box 1 (+ combat pay) only, so a 7,000 contribution covered by 4,000 of wages + 3,000 of 2016-decree
alimony was flagged IRA_DEDUCTION_EXCEEDS_COMPENSATION and charged a 180 excise - fix 6d7a55ec adds Schedule 1 line 2a alimony
(dropped when the agreement date is after 12/31/2018; kept when the date is blank, as line 2a keeps it) to BOTH the line-20 cap
check and the Form 5329 Part III limit. Related, pinned by Hrb2025Sc00172-00180 (no other engine change): the Saver's credit
student test is any part of 5 calendar months and the credit is limited to tax (line 11); a 2024 Roth distribution is Form 8880
line 4; born 01/01/2008 is eligible, 01/02/2008 is not (this app ASKS the question, it does not derive it from the DOB); §30D MAGI
and MSRP both use "exceeds" (150,000 / 55,000 qualify; an SUV's cap is 80,000) and MAGI is AGI after an IRA deduction; the Roth
limit is 0 at MAGI 165,000 ("or more"), 200 at 164,999 (Worksheet 2-2 floor), 3,500 at 157,500; MFS joint-account interest goes
out as a nominee distribution (Schedule B required) and joint estimates are split as the spouses agree (i1040 line 26); MFS
Social Security lived together = 85% of the SMALLER of line 7 and benefits, lived apart ALL year = single figures + line 6d; the
MFS IRA range 0-10,000 applies when only the spouse is covered, and not after a year apart. **Open (owner, no fields added):**
the MFS "lived with your spouse" fact is read only from the Social Security form (an IRA-only or Roth-only MFS filer has nowhere
else to answer it).

**★ Form 8615 line 1 is the child's unearned income AFTER the early-withdrawal penalty (round-2 QA, sc_00151, 2026-10-17).**
2025 Instructions for Form 8615, Line 1: with no earned income, line 1 is the child's AGI (line 11b); the Child's Unearned
Income Worksheet line 2 is "earned income ... plus the amount of any penalty on early withdrawal of savings from the child's
Schedule 1 (Form 1040), line 18" (Example 2: 16,000 - 100 = 15,900). deriveChildUnearnedIncome subtracted wages only, so 2,750 of
interest with a 50 penalty (2,700, not MORE than 2,700) got Form 8615 and tax 142 instead of 136 - fix f6904003 subtracts the
Schedule 1 line 18 penalty. Related, pinned by Hrb2025Sc00151-00160 (no other engine change): interest and dividends are ADDED
for the 2,700 test; the Schedule 1-A Part V senior deduction is cut by 6% of MAGI over 75,000 and is NOT allowed on a separate
return (the MFS age box is still 1,600); Schedule 8812 line 9 and Form 8959 use 200,000 for a qualifying surviving spouse (the
joint 400,000 / 250,000 are for MFJ only; Form 8960 uses 250,000 for QSS); IRA MAGI (Pub. 590-A Worksheet 1-1) adds back the
student loan interest deduction, 50+ uses 8,000 and 80%, the $200 floor never applies at or above the top of the range and never
exceeds the contribution; excess social security is figured per spouse; Pub. 936 Table 1 pools the main and second home against
one 750,000 (375,000 MFS); Form 8959 Part II reduces the 200,000 by Medicare wages; Form 8960 line 5a is Form 1040 line 7a (the
loss after the 3,000 limit). **Open (owner, no fields added):** no medical-mileage input (the 21-cent miles are typed into the
medical total).

**★ An unemployment repayment entry is the SAME-YEAR repayment, netted on Schedule 1 line 7 - never line 24e (round-2 QA,
sc_00145, 2026-10-15).** 2025 i1040 line 7: "If you received an overpayment of unemployment compensation in 2025 and you repaid
any of it in 2025, subtract the amount you repaid ... check the box on line 7 and enter the amount you repaid". Line 24e is ONLY
the Trade Act of 1974 supplemental-benefit repayment; the Pub. 525 sentence sc_00322 (65d28bc2) used to move the entry there
("Deduct the repayment in the later year as an adjustment ... line 24e") is in Pub. 525's SUPPLEMENTAL unemployment benefits
paragraph. Ordinary (1099-G) benefits repaid in a LATER year: $3,000 or less not deductible; over $3,000 -> claim of right
(Schedule A line 16 or Schedule 3 line 13b, the existing section 1341 inputs). Fix eb116838 restored the line 7 netting; the
over-3,000 advisory now says a prior-year repayment does not belong in the entry; UI help text reworded (us-tax-ui abacdbd +
9128079). **Open (owner, no field added):** there is no separate "repaid benefits received in an EARLIER year" input.

**★ Form 8396 line 3 comes off Schedule A home mortgage interest BEFORE the standard-vs-itemized choice (round-2 QA, sc_00141,
2026-10-15).** Form 8396 line 3: "You must reduce your deduction for home mortgage interest on Schedule A (Form 1040) by the
amount on line 3." Line 3 depends only on interest and the certificate rate (the 2,000 cap applies only when the rate is MORE
than 20%), so buildScheduleA now subtracts it (fix 63b7840d). Reducing it afterwards let an unreduced total win the itemize
choice (12,000 x 20% + 5,000 SALT: 17,000 chosen, then cut to 14,600 < 15,750) and left an itemizer's line 15 / 16 on the
unreduced figure. Related, pinned by Hrb2025Sc00141-00150 (no other engine change): Form 8962 line 5 truncates (60,239 / 15,060
-> 399) and is 400 at exactly 4 x FPL, where Table 5 leaves line 28 blank (no repayment limit); 1099-INT/DIV/B box 4 all go to
line 25b (1099-B backup withholding is 24% of proceeds and refunded in full); age-55 separation exception 01 is decided by the
YEAR the filer reaches 55; Form 2210 line 7 stops only when LESS than 1,000, and 110% applies only when 2024 AGI is MORE than
150,000 (rate periods all 7% in the 2025 i2210); Form 8959 tests the total of all W-2 box 5 against 200,000 / 250,000 joint /
125,000 MFS while employers withhold per employee over 200,000; NIIT is on MAGI (tax-exempt interest excluded, alimony
included) and qualified dividends are NII; Schedule B is required for a nominee subtraction at any amount, and the 1,500 tests
on interest and on dividends are separate. **Open:** the engine takes Form 5329 exception 01 as entered (it does not check the
birth year).

**★ The no-child EIC age test: 25 is reached on the DAY BEFORE the 25th birthday, 65 ON the 65th (round-2 QA, sc_00135,
2026-10-16).** Pub. 596 (2025) Rule 11: "You meet the age test if you were born after December 31, 1960, and before January 2,
2001" (also 2025 i1040 EIC Step 4 question 2). `meetsChildlessEicAgeTest` uses the age on the day after the year end for the
25 test and the age on 12/31 for the under-65 test (fix c0e8205a; the engine used 12/31 for both, so a 01/01/2001 birthday lost
the 649 credit). Related, pinned by Hrb2025Sc00131-00140 (no engine change): Form 8615 line 10 is the parents' ACTUAL line 16 -
the Tax Table amount below 100,000 (99,000 MFJ -> 11,614, not the formula's 11,608) - while line 9 at 100,000+ uses the
worksheet; line 18 is the LARGER of 16 and 17; Form 8814 line 9 (qualified share = line 6 x 2b/4) goes to 1040 lines 3a/3b at
QDCG rates; the CTC phase-out excess rounds UP to the next 1,000 (440,001 -> 2,050); Form 2441's 6,000 limit is reduced by
excluded box 10 benefits (Part III line 29) and the care credit is taken BEFORE the CTC; §25D carries forward, §25C and the
§30D personal part do not; §30D uses the LESSER of 2025 and 2024 MAGI and "acquired" = binding contract + a payment.
**Open (no fields added):** the app has no Form 8615 age-18/student "earned income more than half of support" input (the filer
answers the kiddie question) and no §25D utility-subsidy input (cost is typed net of a nontaxable rebate).

**★ Amortizable bond premium over a bond's interest is deductible only up to the bond's EARLIER interest (round-2 QA,
sc_00122, 2026-10-15).** Reg. §1.171-2(a)(4)(i); Pub. 550 (2025) How To Report Amortization: the excess of the premium
over the period's qualified stated interest goes to Schedule A line 16, "limited to the amount by which your total
interest inclusions on the bond in prior accrual periods is more than your total bond premium deductions on the bond in
prior periods"; the rest carries forward (and is deducted when the bond is disposed of). **Open (no field added - owner
sign-off needed):** the app has no input for a bond's prior interest inclusions / prior premium deductions / carryforward,
so it carries EVERY 1099-INT box 11 (and manual) excess to line 16 - right when the bond has history (sc_00122 A, pinned),
wrong for a bond bought this year (C: cap 0; not pinned). BOND_PREMIUM_EXCEEDS_INTEREST now states the cap (a552ad63).
Related advisory wording (a552ad63): the §691(c) deduction is the recipient's SHARE of the estate tax caused by the IRD
(Pub. 559: IRD included this year / total IRD x (estate tax with - without the IRD)); the app still takes it as typed.

**★ A donated car's §170(f)(12) cap is $500 when the charity sells it for $500 or less, and box 5a/5b means no cap
(round-2 QA, sc_00114, 2026-10-15).** Pub. 526 (2025) Cars, Boats, and Airplanes: sold for more than $500 -> the smaller
of gross proceeds or FMV; "Deduction $500 or less. If the qualified organization sells the vehicle for $500 or less and
Exceptions 1 and 2 don't apply, you can deduct the smaller of $500, or the vehicle's FMV"; Exception 1 (significant
intervening use / material improvement, 1098-C box 5a) and Exception 2 (needy individual, box 5b) -> FMV. buildScheduleA
caps the vehicle at max(box 4c, 500) when sold (fix 72398e81; was the 450 sale price), and a 1098-C with box 5a/5b sets no
cap; the sc_00300 CHARITABLE_VEHICLE_1098C_REQUIRED block now fires only when NO 1098-C is on file (it fired on a box-5a
1098-C, which has no box 4c). **A §1033 involuntary conversion is manual capital detail** (fix a1c02edb): a return
whose only capital item is a condemnation award / insurance proceeds (no 1099-B exists) no longer hits the blocking
CAPITAL_STATEMENT_UPLOAD_REQUIRED. **Open (no fields added):** the casualty guided inputs apply only the $100 + 10%
regime - a qualified disaster's net loss ($500, no 10%, Form 4684 window: declared 01/01/2020-09/02/2025, incident
ended by 08/03/2025) is typed; Form 4684 Section B line 38b is typed (no "profit motive" / "prospect of recovery"
inputs); the 30%/50% charitable buckets are the filer's choice (no holding-period check from Form 8283 dates); the §1341
deduction-vs-credit comparison is not computed (the filer enters the winning method; both are blocked).

**★ The MFS SALT cap phase-down is figured on the full $40,000 and halved AFTERWARDS (round-2 QA, sc_00104,
2026-10-15).** 2025 Schedule A State and Local Tax Deduction Worksheet: line 1 $40,000; line 5 $500,000 ($250,000
MFS); line 7 = 30% of line 11b over line 5; line 9 = the larger of (line 1 - line 7) or $10,000; line 10 = the smaller
of line 9 (HALF of line 9 if MFS) or line 5d. So an MFS cap falls 15 cents per dollar over $250,000 to a $5,000 floor
at $350,000 - never 30% off the already-halved $20,000 (MAGI 300,000: 12,500, not 5,000). `saltLimitForStatusAndMagi`
follows the worksheet (fix e9264a55). Non-MFS unchanged. Related, all pinned by Hrb2025Sc00101-00103: one $40,000 cap
per JOINT return; "more than $500,000" means line 11b (after Schedule 1 adjustments), so exactly 500,000 is not
reduced; the reduction cuts the cap, never the taxes (line 10 still takes the smaller of the cap and 5d).
**Open (no fields added):** the app has one mortgage-points entry (in full OR amortized) - it cannot hold a cash-out
refinance's improvement share plus the spread rest, or a paid-off loan's leftover points (released in full unless the
same lender refinances - Pub. 936); the filer types the year's figure. The optional sales-tax table amount and the real-estate-tax day split are likewise typed
results, not computed from the tables / dates.

**★ An employer contribution to an Archer MSA leaves no deduction for the filer's own (round-2 QA, sc_00091,
2026-10-15).** IRC §220(b)(5); 2025 Instructions for Form 8853: "If an employer made contributions to your Archer MSA,
you aren't entitled to a deduction" - Part I (1): complete lines 1-2, skip 3-4, enter -0- on line 5. Any line 1
amount now forces Form 8853 line 5 (Schedule 1 line 23) to 0; the filer's line-2 money is then an excess contribution
(Form 5329 Part VI, not computed - the app has no year-end MSA value). The line-3 limitation stays month-by-month
(eligible on the 1st) / 12. **Open:** line 1 is not auto-read from W-2 box 12 code R (HSA line 9 is, from code W).

**★ A real estate professional's rental is nonpassive only if she materially participates in IT (round-2 QA,
sc_00075, 2026-10-15).** §469(c)(7)(A) only switches off §469(c)(2)'s per-se-passive rule; the rental is then tested
under §469(c)(1) (Pub. 925: "rental real estate activities in which you materially participated aren't passive").
The engine treats an explicit "No" on the property's `materialParticipation` as passive (with the active-participation
allowance); unanswered keeps the old professional-means-nonpassive behaviour. **Open:** the UI control is Yes-only, so
"No" cannot be sent from the form; the same control makes a NON-professional's rental nonpassive when ticked, which
§469(c)(2) forbids for long-term rentals; and the rental form has no related-buyer question for §469(g)(1)(B).

**★ Four more IRS limits the engine now applies (round-2 QA, sc_00062/64/66/68, 2026-10-15).**
(1) **QCD age gate (§408(d)(8)(B)(ii)):** a QCD must be made on or after the owner reaches 70½ (70th birthday + 6
months). The payment date is not captured, so the QCD entries are dropped (and QCD_OWNER_UNDER_AGE_70_HALF_* raised)
only when the owner cannot have reached 70½ at any time in the tax year. (2) **Form 8582 line placement:** a rental
WITHOUT active participation prints on line 2 ("All other passive activities"), not line 1 - line 1 sends a loss to
the Part II allowance by the form's own flow. (3) **Automatic 15% royalty depletion** is capped at the property's
income before depletion (§613(a), 100% for oil and gas); a typed depletion figure is trusted. (4) **§280A(e) before
§280A(c)(5):** rental expenses are first limited to the fair-rental-days share; a below-market rental with no
fair-rental days has a share of 0 - the whole rent is income, nothing is deductible and nothing carries. Capping the
full expenses at the rent (net 0) skips that step and understates income by the whole rent.
**Open:** the rental intake takes the RENTAL share of each expense (no day split), and has no lease-bonus field.

**★ Three IRS limits the engine now applies itself (round-2 QA, sc_00044/00055/00060, 2026-10-14).**
(1) **Simplified Method:** the monthly exclusion is the ORIGINAL cost (worksheet line 2) ÷ the table number; a
prior-year tax-free recovery only CAPS the year's exclusion at the cost not yet recovered (lines 6-8) - it never
shrinks the monthly amount (both the per-person and the per-stream path). (2) **Spousal IRA:** on a joint return
the 6% §4973 excess-contribution test uses the couple's combined compensation less the OTHER spouse's traditional +
Roth contributions (§219(c)) - the same rule the line-20 deduction cap already used; per-person compensation charged
a non-earning spouse 420 on a valid 7,000 spousal IRA. (3) **Form 5329 exception 09** (first home) stops at $10,000
whatever amount is entered (§72(t)(8)(B)); 08 (higher education) has no cap. When a field could hold either the raw
fact or the post-limit figure, apply the statutory limit in compute rather than trusting the entry.

**★ A pre-fill from an uploaded document fills BLANKS only, and says what it did.** Personal > Last year
1040 writes into forms the user owns, so it never overwrites a value already entered; re-applying is
therefore idempotent and safe, and the summary lists both what it filled and what it kept. Pre-fill only
facts the source document actually states for THIS year's return: date of birth is not on a 1040,
IP PINs are reissued yearly, digital-asset and campaign answers are about this year, and CTC/ODC
eligibility changes with age - leave those to the user rather than carrying last year's answer forward.

**★ Azure's `prebuilt-tax.us.1040` folds the unit into `valueAddress.streetAddress`** ("100 MAIN ST Apt. 4")
although the form prints a separate Apt. box - build the street from `houseNumber` + `road`. And on photos
the filing-status checkbox is often unread: a spouse on the "If joint return" name line implies MFJ.




**★ `localhost` in a dev proxy target is a ~200ms tax and a flake source — use `127.0.0.1`.** The backend binds IPv4-only (`127.0.0.1:8080`) and the Angular dev server IPv6-only (`[::1]:4200`), while `localhost` resolves **IPv6 first**. A proxy target of `http://localhost:8080` therefore attempts `::1:8080`, finds nothing, and falls back — measured at **2.126s vs 0.048s of connect time over 10 calls (~45x)**, and **451 `http proxy error` entries in one dev-server log against zero after the fix**. ★ This is the mechanism behind the recurring e2e flake class: `connect ETIMEDOUT ::1:4200`, `page.evaluate: TypeError: Failed to fetch`, and bare test timeouts, all passing on retry, all with 2–10x inflated durations. Proxy config is read at **startup**, so the dev server must be restarted.

**★ "Transient network" is a classification, not an explanation.** That flake class appeared in four consecutive full regressions and was correctly triaged each time — retry passed, a real defect sat elsewhere, move on. The literal address `::1:4200` was in the error text every single time and went unread. When the same non-deterministic signature recurs across runs, stop re-triaging it and go read what it is naming; a recurring flake with a stable signature has a cause.

**★ Splitting on text the document itself prints is an ORDER rule, and order is a property of the render, not of the document.** Form 1042-S prints boxes 3a and 4a on one line, so box 3a's value was read as everything before the "4a" the form prints between them. The two renders of one fixture return that strip as **`"10 4a Exemption code 64"` (PDF)** and **`"10 64 4a Exemption code"` (PNG)**, which split to `10 / 64` and `1064 / nothing`. The same trap caught label-to-value pairing a day earlier. Bound by a POSITION derived from the document's own printed marks - a neighbouring label - and treat `numericOnly`-style "first match wins" as an order rule too. ★ **And when a test contradicts your explanation of a bug, the explanation is what is wrong.** My first test fed the row's five measured glyphs to `orderForReading` and got the same order from both renders, because line grouping runs across the whole page: the divergence was real but not reproducible from the row alone. Log the actual value out of the running system before writing the comment, the commit message or the test.

**★ ...but "order is a render artifact" does NOT cover a row number in a structured table — I over-applied it the same day I wrote it.** Form 1095-A Part III is a thirteen-row printed table whose month names are **pre-printed on the blank form**, so a row's identity is its row number and the label is an echo of it. Azure returned **fourteen** rows on one render, losing the "July" label and pairing every later label with the next row's amounts; keying on the label — straight off the rule above — **shifted six months and lost the annual totals**. The distinction: reading order of glyphs on a page is a render artifact; the row index of a grid the model extracted from a fixed printed table is that table's own row number. Ask which one you have before choosing a key, use the other as a cross-check that warns on disagreement, and settle it against the fixture's AcroForm rather than against whichever rule you reached for last.

**★ A fixture where every box is ticked cannot tell a correct read from an over-read — a perfect score against it is not evidence.** Form 1095-B's Part IV has a 6×13 checkbox grid and all **78** boxes are ticked in the fixture, so **133/133 against its AcroForm said nothing** about whether an UNticked box reads as false, or about what happens when a column header is lost. Both were broken: an absent header made nearest-column file that month's mark under its **neighbour**, so August reported two months' coverage the form does not claim. Found only by writing synthetic cases on the measured geometry. **Ask what the fixture cannot distinguish before trusting the score** — uniform data (all-true, all-same, all-present) is the tell, and the answer is a unit test with the variation the fixture lacks, not another fixture run. Corollary: when a guard exists on one axis of a two-axis attribution, it probably belongs on the other too.

**★ Extraction transcribes a form; it does not correct it — so a field named for a BOX must hold what is printed in that box.** Azure parses an address semantically. On Form 1095-C it reported city "Milwaukee" and state "MI" while the form's **City** box (line 11) held `US 53704`, its **State** box (12) held `Milwaukee`, and its **Country/ZIP** box (13) held `MI`. Mapping `Recipient.Address.City` → `employerCity` is therefore wrong in principle and happens to be right only while the data is sane — which is exactly why the fixtures scramble it. **Ask what a UI field is NAMED for**: named for a box → read the box, by geometry if the model only offers a semantic parse; named for a concept → the parse is fine. The same test settles whether to "fix" odd-looking input: if the form says it, transcribe it and let the user see what their statement actually shows. Corollary: a model's structured output is a convenience, not an authority — it also merged two printed boxes into one field on the same form (`"22910
12770"`), which geometry does not.

**★ A search that finds nothing is a fact about the SEARCH, not about the thing searched.** I grepped Form 1095-C's Part III page for printed row numbers with a pattern that required the number and the name on one line — the layout Form 1095-B uses. It found nothing, and I wrote "its rows are UNNUMBERED" into a commit message, `history.md`, `context.md` and the plan for the next task. **The rows are numbered 18 to 30**; each number is simply its own glyph. The inference would have bought a whole row-discovery mechanism nobody needed. Before recording an absence as a property, weaken the pattern until it matches something and see what comes back, or count what IS there (235 filled fields had to be described by *some* structure). Same family as **an absent artifact is not a zero**. **★ Corollary for OCR work: probe the model the extraction actually runs.** `dump_marks`/`words` use `prebuilt-document`; a form configured for `prebuilt-tax.us.*` gets different OCR for the same page, so a glyph present in one is no evidence about the other. I diagnosed a reader bug from the wrong model's output; instrumenting the real reader settled it in one run.

**★ Read the audit log before theorising about an "it does not work" report.** A report that `1095-p3-c.png` would not extract had me checking UI bindings, directive code and component row caps. One log query ended it: `AUDIT formId=1095-c fileSize=175412` — and 175412 bytes is `1095-b-p3.png`, not `1095-c-p3.png`. **The wrong file had been uploaded into the right form.** The log records formId, size and content type on every extract; start there, and match the size against the fixtures.

**★ Silent misattribution is worse than failure, and a green sweep over real fixtures can hide the bug that causes it.** That wrong-form upload did not fail — it returned **36 plausible values in the wrong rows** (1095-B numbers its continuation rows 29-40, 1095-C's Part III reads 18-30, so two rows overlapped) with nothing in the response saying so. When a reader attributes input to slots, ask what happens when the input is from somewhere else entirely, and refuse rather than guess. **Then test the guard as a pure function:** my matcher shipped past a live sweep of 45 forms with a broken character class — `[\\w-]` is the class {backslash, w, hyphen}, not word characters — because the expected value was always found first and the faulty branch never ran. Seven unit tests found it immediately. **Corollary for any code-set matcher: check for prefixes.** Seventeen of these 56 form codes are prefixes of others ("Form 1098" of "Form 1098-C", "Form W-2" of "Form W-2G"), and a trailing `\b` matches all of them because the boundary between "8" and "-" is a word boundary.

**★ A form uploaded page by page must have each page report only what that page carries — anything else overwrites a sibling page.** Form 1095-C's page 3 prints no VOID or CORRECTED box (they are on page 1) yet reported both as `false`, so uploading page 3 into a statement that already held page 1 **cleared** them; the reverse cleared the self-insured flag. Azure makes the distinction decidable: a box it found and read as empty carries `":unselected:"` **and a bounding region**, while a box it never located has neither — so absent-from-page maps to null and found-but-empty still maps to false. This is the codebase's own null/zero semantic (null = does not apply, false = applies and is false) applied per page. **Check it on every multi-page statement**, and more generally whenever two inputs write the same record: ask what the second one says about fields it knows nothing about.

**★ Taking the FIRST match on a page is only safe when the label occurs once — and "once" is a property of the page, not of the form.** Form 1095-C prints month column headers in Part II as well as Part III. Every fixture carried one Part per page, so `findLabelIn(..., 0)` was right every time — until the whole form arrived scanned as ONE image, when the first `"Jan"` became Part II's and Part III's grid columns landed 400px from its marks. **62 of 169 checkboxes were lost.** Scope a section's search to below its own heading, and when you write a first-match lookup, ask what happens if the page holds two of that thing. Note what saved this from being worse: the column guard discarded marks it could not place rather than filing them under the wrong month — a guard that fails safe turns silent corruption into silent loss, which is better and still not good.

**★ A specialised model is not automatically better than the generic one — compare them on the same page.** `prebuilt-tax.us.1095C` read four ticked checkboxes as `unselected` at confidence **0.364** while `prebuilt-document` read the same four correctly, on the same image. That is independent of the separate problem that our configs named the tax models' fields wrongly. Everything a named model gave for Form 1095-C — five scalars and three checkboxes — was on the page to be measured, so the form moved to `prebuilt-document` and all 169 boxes now read right. **When a model's output looks wrong, try the other model before building around it**, and when a fix spans several pages of one form, check that the merged page equals the union of its pages field for field — that is a stronger statement than any single page's score.

**★ A fixture whose every box holds ONE word cannot test a multi-word box — build the fixture that stresses the assumption.** Forms 1095-B and 1095-C print their name in three boxes; we read one combined value and split it on the assumption that the surname is its last word. Both forms scored full marks against their AcroForm (133/133, 85/85) while the rule was broken, because every shipped box holds a single word. Set the widgets to `"Mary Jo" / "K" / "Van Der Berg"` and it returns **first="Mary Jo K Van Der", last="Berg"**, with the middle initial lost entirely. Ten minutes with PyMuPDF — set the three widgets, call `w.update()` to regenerate the appearance streams — turns a judgement call into a measurement. Sibling of the all-ticked-checkbox rule above: ask what the shipped data never exercises.

**★ Measure a margin before declining to act on it — my estimate was out by 2x and nearly cost the fix.** I read the gap between those name boxes off the single-word fixtures, got ~2x the word spacing, judged that too tight against the 4–8x of comparable rules, and recommended leaving it. Measured properly on multi-word names it is **5x on the tighter form and 34x on the other**. The estimate was pessimistic because single-word boxes happen to sit closer together. When a margin is the reason for not doing something, that margin is the thing to measure. Corollary from the same exercise: **physically impossible test data reads exactly like a bug** — I dropped a word from the middle of "Van Der Berg", leaving a 0.30in hole that genuinely IS a box boundary, and spent a cycle suspecting the code.

**★ One printed box can hold TWO facts, and a config that stores it as one field loses the
other silently.** The IRS prints a single box captioned "State/Payer's state no." - box 17 on
Form 1099-MISC, box 6 on 1099-NEC, box 15 on 1099-R. Azure carries one field per printed box, so
both facts arrive in one string (`"$ NY\n76565"`), and we stored all of it as `payerStateId`,
leaving the screens' state input - 1099-NEC captions it "State (Box 6)" - permanently blank.
Forms 1099-INT, -DIV, -G and -K give the state its OWN box, and their configs differ for that
reason; I nearly read the difference as a copy-and-paste shift in three configs. **When one
config disagrees with its siblings, check the FORMS before 'fixing' the odd one out.** Corollary:
**fixing one fault is what makes the next one legible** - with the state finally split out, the
neighbour was visible as `stateTaxWithheldAmount = 76565`, the state's own ID reported as tax
withheld, because Azure had assigned the same bundled string to the number-typed box beside it.

**★ A fallback that works hides the defect it is covering.** The 1099-INT config asked for
`Payer.RTN`; the model returns `Payer.Rtn`. The key never matched, so someone wrote an OCR regex
on the printed caption and a comment asserting the model "doesn't expose Payer's RTN as a
structured field" - it does, `"786543"` at confidence 0.799 on the fixture already in the repo.
No data was lost, so nothing looked wrong; the weaker route was simply the only route. **Treat a
hand-written recovery path as a claim about the upstream that needs checking**, and when a
comment explains WHY a workaround exists, verify the why - this is the third prose claim in this
file that was false. Same family as *a comment claiming a refactor is not the refactor*.

**★ Count the keys, then ask whether anything FILLS the field - the raw count is noise.** The
named-model audit opened at 325 of 818 configured keys absent from the schemas, which reads like
a catastrophe and was not one: the configs deliberately list several Azure spellings per target
(`Payer.TIN` AND `Payer.IdNumber`), arrays are flattened into the top level with `putIfAbsent`,
`concatFields` consumes keys too, and targets get written by Java through loop variables no
literal grep can see. Asking the one question that matters - *is this target filled by any path
at all?* - took 325 keys to 18 targets to **2 real findings**. **Model every path that can fill
the field before reporting a gap**, and state the metric you are actually measuring: three of my
own passes each inflated the number, the third because it did not parse `concatFields`.
Corollary: this kind of audit compares a key NAME against a schema and **cannot** see a live key
mapped to the WRONG target - a name audit and a meaning audit are different jobs.

**★ Mutation-test an AUDIT before believing a clean result from it.** The box-number meaning
check came back with 219 pairs and zero real mismatches, which is either good news or a check
with no power, and nothing in the output distinguishes the two. Injecting three deliberate box
swaps (1099-INT 1<->2, 1099-MISC 1<->2, 1099-DIV 1a<->3) caught all **six** sides and took the
flag count 13 -> 19; then the config went back byte-identical. **A negative result is only worth
something once the positive control has fired** - the same discipline as mutating a rule to see
the explanation change, applied to the measuring instrument rather than the code. Corollary: when
an audit's own regex produces the flags, expect most of them to be ITS faults, not the code's -
5 of 6 type flags here were `^qualified` and `Income$` matching legitimate amounts, and 10 of 13
box flags were scratch keys. Triage before reporting.

**★ A number and a checkbox can be offered for the SAME printed box - take the one the box
actually is.** Form 1099-LTC box 4 is a checkbox ("4 Qualified contract"), and Azure returns
both `Box4` (a boolean selection mark) and `Box4Amount` (a number) for it. The config mapped the
NUMBER onto the UI's boolean, and because the generic field pass runs before the form's
post-process, that number would have beaten the `putIfAbsent` filling the flag from the selection
mark. It never did, because `Box4Amount` reads empty at confidence 0.953 - **a populated ZERO
would have unchecked a box the form has ticked.** Compare the model's field TYPE against what the
target's name claims, and when a post-process holds the authoritative value, let it `put` rather
than `putIfAbsent` - deferring to whatever ran first is only safe if you know what that was.

**★ "Reserved" on this year's form can mean the concept MOVED TO ANOTHER FORM.** Form
1099-MISC box 14 carries a number and no caption on Rev. 4-2025 - no fillable widget either,
while every other money box has one, and "golden parachute" appears nowhere in the document. The
concept relocated to **Form 1099-NEC box 3**. Our config still maps 1099-MISC `Box14` to it,
which is harmless (empty at confidence 0.428 on a 2025 form, and CORRECT on a pre-2025 upload
someone may still file) - so it stays. **Before calling a cross-form mapping stale, find where
the concept went**, and check the AcroForm widgets and tooltips, not just the page text: three
independent signals settled this where the text alone was ambiguous. Same family as
*"reserved for future use" can mean RELOCATED, not repealed*, now observed across forms rather
than across lines of one form. **And it is the concrete cost of having no form-YEAR check.**

**★ A render difference is usually an ORDER difference, and an order-dependent reader turns it
into loss AND misattribution.** I reported that "1099-da.pdf loses the whole state section".
Both renders contain every printed value; Azure just emits them in different orders - the PNG
interleaves caption and values, the PDF groups all three captions then all six values. A line
walk that takes "the lines after the caption" therefore read the next two CAPTIONS, hit its own
`"15 state"` stop-word and reported success having read nothing - while the NEXT box's walk
collected those six values and wrote a state IDENTIFICATION NUMBER into a tax-withheld field.
**The reader's own stop-word guard is what silently zeroed it**, and the guard is correct; it is
the order-dependence around it that is not. So: never conclude "this render has worse recall"
before diffing the OCR CONTENT of both - and when a reader collects N values after an anchor,
ask what it does when the anchor is immediately followed by its own stop-word. Extends
*OCR reading order is not a property of the form*, which warned of a SWAP; this is the same
cause producing a silent shift into the wrong box.

**★ Diff BOTH renders of a fixture FIELD BY FIELD - it finds faults no single render can
show.** Form W-2G prints "City or town" twice, and its config had ONE fan-out slot where the
four sibling address captions all have two, so the winner's city was read and DISCARDED.
Scarborough was sitting in the PDF's key-value pairs the whole time. Nothing about either render
alone looks wrong - only `comm -13` over the two field sets shows it, and the same diff then
drove every remaining gap to a named cause (a merged caption, three unreported selection marks)
instead of a vague "the PDF is worse". A field-set diff of both renders belongs in the routine
check for every fixture.

**★ A mutation that reddens NOTHING is telling you your explanation is wrong, not that your
code is safe.** Having just written the rule about mutation-testing an audit, I mutated the new
geometric readers against their own tests. One mutation - giving the column the 2% left slack
used elsewhere - reddened nothing, and the test carried a comment asserting that *any* left slack
would swallow the neighbouring column's amount. **The comment was false**: the margin is 0.410in
(3.9 caption heights) against a 2% slack of 0.170in, and it takes 5% to break it. The code was
fine; the stated REASON for it was not. Treat a no-op mutation as a finding about the
justification, re-measure, and write the measurement into the comment - a fourth prose claim in
this file corrected by checking it.

**★ A matching KEY SET is not a matching extraction - diff the VALUES.** Having closed every
missing field on Form 1099-DA, both renders reported 58 fields and I nearly called it done. The
value-level diff found three filer-block fields where the PDF is wrong -
`filer_country = "+1 545
1234
US"`, `filer_zip = "KOKO
12345"` (box 1b's asset name bled into
the ZIP) - none of which a count or a key list can show. **Count agreement is the weakest form of
agreement**: it says the same slots were filled, not that they hold the same thing, and it is the
form of agreement a bled or merged value preserves. Sibling of *don't diff a human-readable
listing*, where the opposite error cost me a false "byte-identical" claim - both say the same
thing, that the comparison must be over the DATA.

**★ Ask where the box is printed relative to its caption before pairing them.** Form 1099-DA's
boxes 2, 5 and 9 have captions that WRAP over two to four lines with the checkbox UNDERNEATH,
while `readSelectionMarks` pairs a mark with a label on the same ROW - so three ticked boxes read
empty even though Azure reported all 16 of the form's marks on both renders, matching the
AcroForm one for one, including the one unselected. **The data was never missing; only the
pairing was.** When a checkbox comes back empty, dump the marks and the captions with their
geometry and look at the layout before assuming poor recall - and validate the pairing rule
against the fixture's AcroForm BEFORE writing the reader, which here turned a design question
into a table lookup. Note too what made it safe: box 6 prints three marks on box 5's own rows,
so the caption's horizontal span, not nearest-below, is what keeps them apart.

**★ When one party's block is wrong and the OTHER party's identical block is right, the labels
are fine - it is the value REGION.** Form 1099-DA's FILER telephone, country and ZIP came back as
`"12 555"`, `"+1 545 1234 US"` and `"KOKO 12345"` on the PDF, while the RECIPIENT's three boxes -
same captions, same config fan-out, same page - were correct on both renders. That asymmetry is
the diagnosis: nothing about label matching or config can explain it, so the fault is which words
Azure paired with the label. Read the cell from its own geometry instead, and note what the
region got wrong that geometry gets right: box 1b's "KOKO" is both to the RIGHT of the ZIP
caption and ABOVE its value band, so a two-sided cell test excludes it twice over. **Look for the
working twin before theorising** - it localises the fault in one observation.

**Personal forms: one list of required fields (2026-10-13).** Which fields a Personal form requires lives in
`us-tax-ui/src/app/utils/personal-requirements.ts` only. Both the form's save message ("Saved. Some required fields
are not completed yet: …") and Get started > Your checklist read it, so they cannot disagree. When a form gains or
drops a required field, change that file (and the template's `required` highlighting) together. A new compute flag
gets a Fix link only once it is added to `us-tax-ui/src/app/data/flag-form-links.ts`. A flag about one dependent must also carry `withDependentId(dep.id())` (and one about a particular statement `withFormId(...)`), or the checklist cannot tell which tab to open.

**1099-B term with no box 2 (2026-10-14).** `derive1099BBox` takes the term from, in order: an explicit Form 8949
category, the box 2 short/long flags, a date acquired of "INHERITED" (long-term, IRC 1223(9)), then the dates (more than
one year = long-term). A sale whose term cannot be derived is dropped from Schedule D, so any new text value allowed in
column (b) ("VARIOUS" etc.) needs a rule here too.

**Self-employed LTC premiums are age-limited per person (2026-10-15, sc_00215).** `seLongTermCarePremiums` on the
se-deductions form counts toward Schedule 1 line 17 (Form 7206 line 2) only up to the §213(d)(10) band for the owner's
age at year end — `ReferenceData.ltcPremiumAgeLimit` (2025: 480 / 900 / 1,800 / 4,810 / 6,020). The Pub. 974 PTC second
pass must use the same eligible amount (`SeDeductionsResult.eligibleLtc`), never the raw field. Reuse the helper when the
Schedule A medical LTC gap (outstanding.md) is closed.

**Form 4562 line 12 is the ALLOWED §179, not the elected one (2026-10-15, sc_00219).** `computeScheduleC` applies the
§179(b) aggregate limit (dollar cap, phase-out, business income incl. wages) and records {requested, allowed} in the
`SECTION_179_LIMIT` ThreadLocal (reset at the start of every computeScheduleC). `buildForm4562List` must read it: line 12 =
this form's proportional share of the allowed amount, line 13 = the rest. Any new path that builds Form 4562 has to do
the same, or the form disagrees with Schedule C line 13.

**Round-2 SE scenarios: pick amounts where Schedule SE rounding conventions agree.** Rounding every line (our engine,
H&R Block) and carrying cents can differ by 1 on line 12 / 13 (e.g. 4a 184,700 → 27,192 vs 27,193). New runs use amounts
where both give the same SE tax and half; a kept round-1 run grades the per-line figure H&R Block printed.

**Rental expenses entered as whole-year totals are split ONCE, up front (2026-10-16, outstanding.md A1).**
`applyRentalAnnualTotalsSplit` rewrites the rental-income forms' property lists to the rental share and adds the
personal real estate taxes / qualifying mortgage interest to `standard-deductions-taxpayer` before `prepare()` captures
either form. Every later reader therefore sees rental-share figures - never split again downstream, and never read
`expensesEnteredAs` anywhere else. A new rental expense field must be added to `RENTAL_SPLIT_FIELDS` unless it is a
direct rental expense (Worksheet 5-1 line 2d), or a whole-year total will be deducted in full.

**Rental material participation is not a universal "nonpassive" switch (2026-10-16, outstanding.md A5).** For a
long-term rental (`rentalActivityType` blank / LONG_TERM) only a real estate professional's participation can make it
nonpassive (469(c)(2)). Only the Pub. 925 exception types make a non-professional's Yes count - and those properties,
when passive, never get the $25,000 allowance (they go to the "other passive" pool). Any new path that classifies a
rental as nonpassive must follow the same three-way rule (royalty / exception / long-term).

**A §465 carryover belongs to one activity (2026-10-16, outstanding.md A49).** A prior-year at-risk loss is released
only against the room of the activity that produced it (§465(a)(2)) - never pooled across properties. Any new
carryover input for an at-risk activity goes on the activity, not on the parent form; a total that cannot be matched
to an activity is carried forward with a note, not released against whichever activity has room.

**A held rate table is checked against the published table, row by row (2026-10-19, OPEN_QUESTIONS B35).** Six of
the eight MACRS mid-quarter rows in the engine were wrong - none of the six totalled 100% - and had been used live. Any percentage
table copied into the code (MACRS, AMT, locality limits) gets a unit test that compares it to the IRS PDF figures or
to a generator that reproduces them; a depreciation row must total exactly 100%.

**A statement belongs to the return of the person it was issued to (2026-10-25, D-1a-1 and root causes 1-2).** Every
compute read of a household statement list goes through `ownEntries()` / `ReturnStatementOwners`: an entry whose person
field is another household member's SSN is left off this return (income AND withholding together). A blank person field
stays on the primary / MFS-head return (advisory) and is dropped on the MFS-spouse leg and a dependent's own return. A
new statement type gets its person field in `ReturnStatementOwners.OWNER_FIELD`, `StatementSsnRules` and the UI
`newEntrySeed`; a new statement read in TaxReturnComputeService uses `ownEntries`, never `listEntriesWithData` (except a
consumer that legitimately reads another person's statements, like Form 8814, with a comment saying so).

**A box the screen says is "applied automatically" must be read by compute (2026-10-25, root cause 3).** 1099-G box 1,
W-2G box 1/7, 1099-C box 2, K-1 guaranteed payments, K-1 net section 1231 and K-1 QBI were saved and never read. When a
statement amount and a typed amount describe the same line, say which wins (additive, floor, or typed-wins) in the code
comment and in the screen's help text, and raise an advisory when they disagree.

**A blank date or amount never means "the most generous answer" (2026-10-25, D-2555-1/2).** A missing qualifying period or
wage figure excludes nothing and blocks; it is not 365 days or "no limit".

**One form, one limit, across the people on a joint return (2026-10-26, D-4797-2, D-w-2-1, D-4562-11).** A joint return files
ONE Form 4797, one Form 4562 Part I and one Schedule 3 line 11 per person: section 1231 nets across both spouses before
anything is called capital or ordinary; a K-1 section 179 shares the dollar and business-income limits with Schedule C / F;
social security tax and tier 1 RRTA tax share one $10,918.20 limit per person. Never compute a limit twice in parallel.

**An amount a schedule does not take is not printed as if it were (2026-10-26, D-4562-10, D-6781-6).** A depreciation
asset that matches no business, farm or property, or a Form 6781 row of another person, is left off the attached form
with an advisory - the attached form and the tax must agree.


**A statement screen's slot map is checked against the IRS PDF's field rectangles and printed box labels (2026-10-26,
D-k1-1065-1, D-k1-1041-1).** Generated semantic field names can be wrong; a slot is in the box whose printed label sits
above it. A re-key ships with a migration that moves the saved values to the box they were entered in.

**A test the law applies in the year property is placed in service is not re-applied in later years (2026-10-26,
D-4562-2).** Section 179's more-than-50% business use is tested when the asset is placed in service; a later drop is
recapture (Form 4797 Part IV), not a lost election.


**Ticked tax scenarios are checked before Compute return, as a warning, never a block (2026-11-02, owner).** A ticked
scenario with none of its statements or forms entered (or without the item it marks `required`, e.g. a dependent for
"children under 17") is listed in a "Before we compute" dialog: Go to Your checklist / Compute anyway / close. Every
choice is written to `audit_log` (action `compute_scenario_warnings`, resource = tax year, details = what was shown and
chosen) so a later complaint can be checked. Logic: `us-tax-ui/src/app/data/scenario-completeness.ts`. A new scenario
needs nothing extra; add `required` only when one item is indispensable.

**The app does not amend a filed return (2026-11-02, owner).** No 1040-X scenario; Select tax scenarios tells the user to
contact an accountant or tax professional.

**Household facts asked once; conflicting answers block, non-overrideable (2026-11-03, owner).** Marital status for the year, a nonresident alien spouse, when the spouses lived together and a year-end legal separation are asked only on the Filing status form; every rule reads them from there (`FilingStatusConsistency`: strict July-December test for HOH / 8839 / 2441, form-worded checkbox for Form 1040, legal separation only for the EIC rule). Other screens must not ask them again. Any combination of answers the IRS rules out (Filing status vs itself, vs the spouse's Identification / date of death, vs the spouse's filing status) is a blocking flag registered in `NonOverrideableFlags`; tests must save complete facts (`e2e/tests/helpers/filing-status-facts.ts`), never override past such a flag.

**No formatting characters in the database (2026-11-03, owner).** SSN / ITIN / EIN / TIN fields are saved without dashes or spaces, the address phone and ZIP as digits only. Backend: `InputNormalizer.normalize` on every save path (PersonalDataService.savePersonalForm, StatementDataService create/save, DependentService); a new TIN-carrying key must end in SSN/TIN/EIN/IdentifyingNumber or be added to `EXTRA_TIN_KEYS`. Output forms print them formatted (`InputNormalizer.formatSsn/formatEin/formatPhone` at the setter). UI inputs use `appTin` / `appDigitFormat`, which keep digits in the model and add the formatting on screen. e2e read-backs of saved values expect digits; output assertions (header, form1040) expect the formatted number.

**Formatted numbers and dates: digits only, validated (2026-11-02, owner).** SSN / ITIN, IP PIN and date fields never make the user type dashes or slashes: use `appDigitFormat="ssn" | "pin"` (`directives/digit-format.directive.ts`) and `<app-date-input>` (`components/date-input.component.ts`); both validate with `utils/id-validation.ts` and every invalid value shows a message saying what is wrong and how to fix it. A date field emits 'YYYY-MM-DD' only when complete and real. Migrated screen by screen with the tax year: done - Identification.

**No hard-coded tax year (2026-11-02, owner).** Screen text and calculations take the year from `us-tax-ui/src/app/tax-year.ts` (`TAX_YEAR`, `PRIOR_TAX_YEAR`, `FILING_YEAR`, `AGE_65_BORN_BEFORE_YEAR`, `TAX_YEAR_START/END`), never a literal 2025 / 2024 / 2026. The backend's one source is `ReferenceData.TAX_YEAR` (`CurrentContext.DEFAULT_TAX_YEAR` points at it, and `GET /api/reference-data` returns it; the UI warns in the console on a mismatch). Kept as literals: saved field names (`...2025`), IRS form revision labels ("Rev. 4-2025"), code comments. Text follows the law year (`TAX_YEAR`), not the topbar's `YearScopeService.activeYear`. Migrated screen by screen (owner): done - Identification.

**No browser dialogs (2026-11-02, owner).** Never window.alert / window.confirm / window.prompt: use AppDialogService
(`confirm`, `alert`) or `confirmDataLoss` (both async - await them). e2e answers them with helpers/app-dialog.ts.
The loading overlay is invisible for the first 400 ms of a request (it still blocks clicks); don't make it show at once.

## Tax Return Save as PDF (2026-12-03)
- Save as PDF opens the filled IRS PDF in a new tab: saveFormPdf / openPdfTab + showPdf (utils/form-pdf.ts); the tab is opened
  before anything is awaited. printTaxForm (only the form prints) is the fallback for a form with no template.
- A pdf-lib fill finds fields by their semantic leaf name (fillAcroFormByLeaf) and writes text with setFieldText (fits MaxLen);
  never form.getTextField(bareName) or the CSV's old IRS name. Every preview honours __e2eSkipPdfFlatten.
- Every semantic PDF a preview fetches must be in us-tax-ui/public/irs. Check a change with the database probe
  (us-tax-be/scripts/taxreturn/README.md).

## Statement screens follow the IRS Copy B (owner 2026-12-02)
- A statement screen copies the current IRS Copy B (or the only copy) box for box: same boxes, labels, numbers, and split or
  combined address boxes as the paper. No VOID / CORRECTED boxes.
- Year moves: a box that is the same keeps its screen key and backend field; new boxes get new names and their own column; a
  box whose meaning changed gets a new name. When an address splits, the screen also fills the old combined field on save until
  the logic round retires it. Non-IRS statements (SSA-1099, RRB-1099, RRB-1099-R, 499R-2/W-2PR) keep their own layouts.
- A statement box must never be able to fail the whole save: no text column shorter than what a user may type in its box, and no
  database check on a typed value (check at compute). After changing a statement screen, run
  `STATEMENT_SAVE_PROBE=1 PROBE_FORMS=<form> npx playwright test statement-every-box-saves` (every box saves and reopens).
- Upload reading by position must work on BOTH renders: the PDF is a full 8.5x11 page, the PNG is cropped to the form. A cell
  edge or depth stated as a fraction of the page width/height drifts between them - prefer edges taken from labels on the page,
  depths in label heights, and a small inset slack. After changing extraction, run the upload check on the changed forms only:
  `STATEMENT_UPLOAD_CHECK=1 PROBE_FORMS=<forms> npx playwright test statement-upload-2026` (PDF + PNG, both variants).

## Personal screens: order, the spouse's tab, one answer per return, pre-set answers (owner 2026-12-12)

- **Personal is in flow order, not A-Z**: About you, Your address, Marital and filing status, Crypto and other digital assets,
  Election campaign fund ($3 choice), Someone who can talk to the IRS for you. One order for the sidebar, Prev / Next, the guided
  check and Your checklist, on both spouses' tabs (`ShellComponent.personalTaxpayerItems` / `personalSpouseItems`; never sort
  them). The other sidebar sections stay alphabetical.
- **The spouse's tab speaks about the spouse (to the Family Head)**: "About your spouse", "Your spouse's address", "Someone who
  can talk to the IRS for your spouse" - one wording in the sidebar, titles, checklist, links, backend messages (`ScreenNames`)
  and e2e. The per-tab name is `after_spouse` in `ux-research/review-2026-12/names/names.json` (gen.py). Names without "you"
  stay.
- **One answer per joint return; pointer screens are not listed**: digital assets, the $3 choice (both spouses' choices) and the
  person the IRS may call are answered on the Family Head's tab on a joint return. The spouse's copy is not in the sidebar,
  Prev / Next or Your checklist unless it still holds old answers (`pointerHoldsOldAnswers`); then it stays until cleared there.
  On separate returns each spouse has the full screen.
- **A pre-set answer is saved only on Save** - never on Next, Prev, a link or the sidebar; the reason is shown; it never replaces
  an answer the user gave; it is not set where the app can see an exception.
- **ZIP sets State**: a ZIP code fills an empty State and says so; a State that does not fit gets a hint and is never changed.
- **Residency pre-answer**: a U.S. mailing address pre-answers "main home in the United States for more than half the year" Yes,
  with the reason; not for a U.S. territory (the Form 1040 box means the 50 states and the District of Columbia); a foreign
  address takes the app's Yes back and never answers No.
- **The designee's 5-digit number** is any five digits, 00000 included (Form 1040 instructions: "any five digits the designee
  chooses").
- **Statement summaries** (`/api/statements/entry-summaries`) read a Form 1099-DA's recipient number from its per-copy key
  (`StatementDataService.summaryRecipientTin`).

## Your checklist is the home of the return (owner 2026-12-12; screen review 2026-12-13)
- **One screen, two routes**: the sidebar's first item (`data-home="your-checklist"`, every person tab) and the last Get started
  step (`data-form-id="your-checklist"`). As home it shows no step bar. The name is "Your checklist".
- **Start page**: after sign-in, once Get started is finished (last year's return uploaded or skipped, a situation ticked, tax
  statements chosen), the app opens on it; a new user starts on Last year's return; a reload of the same browser tab keeps the
  page (`utils/session-start.ts`, session storage; sign-out clears it).
- **Scope follows the return**: joint / single / head of household = ONE list on the Family Head tab, grouped You / Your spouse /
  each dependent; separate returns = one per spouse; a dependent with an own return = an own list. A tab with no return of its
  own has no checklist (its Get started ends before it; the home item opens the Family Head's). Say "dependent", not "child".
- **Order**: band, Things to fix or check (must-fix first), people, Tax Statements, Questions to answer, Done. Personal rows are
  the shell's arrays in their order - never re-sorted. Finished rows fold away; a list keeps its order when they are shown.
- **Words** (`utils/checklist-model.ts`): To do / In progress / Done / Fix this, Optional, Not added yet; buttons Start / Open;
  "work out", never "compute"; dates month/day/year.
- **Done rule**: every required answer of every person on the list, every statement added or taken off, no ticked situation with
  nothing entered, no must-fix message. Optional questions never count. A situation's untouched screens read Optional once the
  situation has something entered; a saved screen is Done unless a must-fix message points to it (then In progress).
- **Messages**: one message per flag, shown as the message and ONE button named by the screen (outstanding N-7 owns the wording).
- **"I didn't get one"** only on a statement with no entry holding data; it warns that income is taxable without a form, deletes
  the empty placeholder entry and unticks the statement. Nothing new is saved.
- **The band** reads only what the app holds (`TaxReturnService.tabComputation / tabComputedAt / tabInputsChanged`); a return
  read back from an earlier visit has no date and is named as such. "Work out my return" asks the top bar for its own click.
- **Never write a signal from a template binding** (the shell's `selectedPerson` is one): names for another tab come from the
  names table (`screenLabelsOnSpouseTab`).

- **Yes / No questions (2026-12-13):** on an input screen a Yes / No question is the shared `app-yes-no` control (standard S60,
  checklist item 33); a raw two-answer radio pair fails `yes-no-guard.spec.ts` unless allow-listed with a reason. Statement
  forms and Tax Return forms are exempt. The control never changes what is saved and never pre-chooses an answer.
- **Address country (2026-12-13, V748):** the address screens save the country NAME, as Form 1040 prints it; never a code
  linked to a lookup table. A foreign address needs street, city and country; province and postal code never stop the return.
- **At-risk order (2026-12-13):** basis, then at-risk, then passive, for passive AND nonpassive Schedule K-1 losses; a typed
  amount at risk wins over the estimate from items K and L. **Adoption on a joint return:** the couple is one filer - expense
  amounts typed by both spouses for the same child are added (with a notice), facts and employer benefits come from one copy.
- **Form 4684 Section B (2026-12-14):** a recurring casualty stops the return only when the activity may be passive -
  `niitBusinessUse` = active_business, or safe_harbor_rental with real estate professional = Yes, is nonpassive (same rule as
  Form8960OtherDispositions.qualifies). An inherited item is always held more than one year (Form4684SectionB.heldOverOneYear, also the
  Section A personal part). A rental home with no personal days is still a split row at 100%: basis = cost - depreciation.
- **One form, two screens (2026-12-14, Form 8853):** a screen may show part of a saved form - its Clear all and hidden-field clearing touch
  only its own keys, a shared opening answer is worked out from both parts (utils/msa-ltc-parts.ts), "saved" / "answered" are judged per
  part, the old form id stays a working screen. A situation whose screen moved keeps its frozen formIds and is remapped in
  SCENARIO_SCREEN_IDS. A statement figure that fills a blank is shown under the box it fills ("Left blank, the return uses $X"), never
  copied into it. TaxReturnComputeService has 28 constant-pool entries left (32,439 of 32,467): new logic goes in small classes.
- **The dependent's tab (2026-12-14, screen review D1-D7, N-36 (8)):** "About <name>" holds only the dependent's facts; "Own tax return"
  (`own-return-dependent`: the dependent_own switch on Save, the own return's mailing address and digital assets answer, last year's Form
  2210 figures) and "Trump account" (`trump-account-dependent`, Form 4547 - the ADULT's election) are their own screens. Every screen that
  saves the dependent record sends the whole record back (the PUT replaces it): re-read it just before saving and change only your keys
  (trumpAccount, ownReturn). The own-return input screens (utils/dependent-screens.ts DEPENDENT_OWN_RETURN_SCREENS) are listed in EVERY
  build only while the own return is on or one holds saved answers; About and "A child's interest and dividends" always. Trump account
  is listed only while trumpAccountAsked (born after December 31 of tax year - 17: the election is made in the filing year) or an
  election is saved. One citizenship question on `citizenship` + `usCitizenNationalOrQualifiedAlien` (CITIZENSHIP_CHOICES): 'us' + Yes =
  citizen / national / green card; the qualified-alien follow-up only with the own return. A pre-set answer (own support "We assumed No")
  is saved only by Save and its note stays until the user picks an answer. A dependent's own return: RequiredBlanks checks only the
  address and the digital assets answer there (DependentOwnReturnAnswers, both non-overrideable), the parents' answer is never copied.
- **Form 8814 (2026-12-14):** "your child" = son, daughter (incl. legally adopted) or stepchild - no foster child (Form8814Parent.parentsChild;
  UI form8814ParentsChild). Any child statement of other income blocks the election. An election entry needs the child's SSN; seeds of
  child-interest-dividends must carry childSsn. Married filing separately: the custodial parent considered unmarried elects regardless of
  income, otherwise the higher taxable income. The screen is listed on a dependent's tab only while it can apply or holds a Yes.
- **Schedule C (2026-12-14):** a Form 1099-NEC / 1099-K names its business with businessKey ("C:name:<businessName>", else "C:<index>");
  BusinessStatementLinks reads it; one business is never asked. Line G and July-December miles at the standard rate are required (blank
  stops the return); new seeds must give them. Only true Form 1099-NEC box 1a counts for the line 1 statement. A "Less common" group opens by
  itself only on an answer that says its situation applies.
- **Form 4797 (2026-12-14):** A sale paid over several years keeps its Form 6252 answers on the installment row with the same description and date sold; Form 4797 skips the sale. Section 1244 stock is entered only on Sales of investments and property. The earlier-years section 1231 losses are asked once per joint return (Family Head copy). A prefill copies the date acquired (not placed in service) and the business-use percentage.
- **Sales of investments (2026-12-14):** one component in parts (keepOtherParts on save); a removed question keeps its saved key set on save; a joint blank that raises an exclusion fails closed ($250,000) and stops while it matters. A CHECK constraint on a saved code must allow every value the screen offers (CapitalTransactionBoxVocabularyTest).
- **Dependent capital screen (2026-12-14):** when a household screen moves into parts, a dependent's copy is its own component; a
  section that needs a particular statement is shown when THAT statement is on file (or a value is saved), not for any statement of the
  same family (employer shares: Form W-2, 3921, 3922 or a Form 1099-R with box 6); dependent wording lives in a small class keyed on
  dependentOwnReturn (DependentCapitalMessages), never in new flag codes.
- **Age at the end of the year (2026-12-14):** a qualifying-child age test uses the age reached on January 1 of the next year
  (EicInputs.ageAtYearEnd / childAgeAtYearEnd; UI utils/tax-age.ageAtEndOfTaxYear) from the full date of birth whenever one is saved
  (Dependents, a dependent's own children); never subtract birth years when a full date is available. A screen whose answers the engine
  already rules unusable is not listed; saved answers keep it listed with a note.
- **Form 2441 (2026-12-14, V762):** one form per joint return - the spouse's tab is a pointer; column (d) is the full cost less line
  28; lines 4 / 5 each use their own earned income base (taxable benefits included); combat pay is asked twice per person (benefits,
  line 19; and the credit, lines 4 / 5); the IRS code words are choices on the screen and the calculation writes the word; the person
  and provider checks live in ChildCareRules.
- **Household withholding (2026-12-14):** a household employer who withheld federal income tax must give a W-2 (Instructions for
  Schedule H); that pay is never on line 1b - it comes from the W-2 or a Form 4852 (line 1a, withholding line 25a).
- **Chapter 11 (2026-12-14):** a person-level fact - About you / About your spouse / a dependent's Own tax return ask it; its keys stay
  on employment-income-*, merged into a fresh read of that form on save; Jobs and wages shows it as a fact with a link and passes the
  keys through. A stop whose resolution names a screen a dependent's tab lacks is reworded in DependentMissingW2. Optional ticks save
  false when unticked under wages = Yes, so the "no W-2" stop still fires.
- **Owner follow-ups (2026-12-14, V759):** Form 8839 line 5 - this year's employer adoption benefits come off line 5 only when it
  holds this year's costs (adoption final). Schedule 1 line 23 (Archer MSA) comes only from Form 8853 line 5; no typed box. A dependent's
  citizenship is one of six saved values - dependency test: all but other; credits: the first four; Schedule 3-A qualified alien:
  us_citizen / us_national / lpr; Form 4547 line 7: us_citizen only; an old 'us' is never a citizen. Form 4547 for a child who is not
  your dependent: personal form trump-account-children; listing the child is the election; a child whose SSN is also a dependent is
  taken from Dependents.
- **Schedule C line 1 (2026-12-14, V760):** statement amounts are never copied into a saved box; line 1 = forms read for the business
  (BusinessStatementLinks.line1 / the screen's line1Shown) - formsAmountNotBusinessIncome (floor 0) + grossReceiptsOrSales + Form
  1099-MISC box 3 picks; statutory employee: typed, else statutory W-2 box 1. Backend and screen use the same total. A statement
  amount shown on an input screen is read-only with an Open link and is added, not copied; the box asks only for what is not on the forms.
- **Per-activity carryovers and person-level statuses (2026-12-14):** a carryover the IRS attributes to an activity is typed on that
  activity only; a household total is shown read-only; a bridged total is used only when no activity has its own amount. A per-business
  yes/no that implies a person-level IRS status (Form 4361) sets it in memory; the person-level question stays when the status covers
  income outside the businesses.
- **Depreciation (2026-12-14, V755):** an earlier-year asset's blank bonusDepreciationElected means the special allowance WAS taken
  (BonusElection.claimedEarlier); this year's blank = claimed; a fixture that wants none says false. A blank Used for, date placed in
  service, which activity (2+ of that kind) and a vehicle's business use with only business miles are non-overrideable stops
  (DepreciationRequiredAnswers); DepreciationAssetInputs works business use out from the miles and puts 25 / 50-year property on
  straight line before any figure reads an asset. assetKind is screen-only; the return reads period, method, convention. An election on
  an earlier-year fact defaults to what the law did automatically and is asked as "did you elect out" (Yes / No).
- **Opening questions and statement confirmations (2026-12-14, V756):** an opening question never traps income that arrives on another
  statement (Schedule K-1 dividends count as dividends on file). No "have you entered every statement" confirmations - the list of
  statements is the check; a Yes with nothing entered is the only stop (Dividend income, Interest income, Sales of investments and
  property - the household copies AND the dependent's copy).
- **Form 2555 never excludes pay that is not in income (2026-12-14):** every reader gets the answers through
  TaxReturnComputeService.foreignEarnedIncomeBareKeys, which limits the wages to the person's wage income on the return
  (Form2555WagesInIncome); a blank or wrong "already on a Form W-2" answer is a stop. e2e seeds with foreign wages must answer
  foreignWagesAlreadyInIncome (true with a Form W-2 that covers the pay, false with none).
- **Form 2555 (2026-12-14, V763):** filed when the person claims the foreign earned income exclusion OR the housing exclusion /
  deduction (Form2555Build.applies); without the exclusion Part VII stays blank and line 42 is 0. Build every Form 2555 (filed,
  worksheet, line 50) through Form2555Build - never re-assemble it in TaxReturnComputeService. Line 20a is the GROSS business income;
  the business expenses come off only through line 44 (Form2555Line44Fill) - never feed a net profit into line 20a. Any "compensation"
  figure (IRA, Roth, Form 5329, 529-to-Roth) goes through Form2555Compensation.less when Form 2555 applies. Income earned in the United
  States on business (line 18 col (f) / line 14 col (d)) comes off line 27 unless the U.S. workday split is used. An explanation Form
  2555 asks to be attached (waiver, line 15c) is the person's one attachedStatement; it is asked only while Form2555Statement.purpose
  says the form wants it, and reaches the return through general_info "statement".
- **Two-treatment elections (2026-12-14):** a choice between two treatments the IRS leaves to the filer (exclusion vs credit) is two
  named rows; the comparison comes from the worked-out return (both ways, not saved) - never browser arithmetic - and a choice that
  binds later years carries that note next to it.
- **Farm statements (2026-12-14, V758):** Forms 1099-G box 7 / 9, 1099-PATR, CCC 1099-A and 1099-MISC box 9 are placed by
  FarmStatementLinks: the farmKey link (F:... / FR:...), else the person's only farm or farm rental; never fill a farm from a statement
  that names another place. A blank participation answer that changes the figures stops the return (Schedule C line G, Schedule F line E
  always; Form 4835 line A only with a loss or a carried passive loss). The spouse's Schedule J copy is read only on a separate return;
  a joint return has one Schedule J. Farm rental assets (farm_rental) use the business depreciation engine; only a cash rental (rental)
  uses the rental engine. A farm rental's section 179 joins the aggregate limit through FarmRentalSection179 (join before
  computeScheduleC, rerun after it); never allocate section 179 to a farm rental outside that path. Its share crosses passes of ONE
  return only: it is pass state (ComputeState.local), so another return worked out in between runs in a clean frame
  (FarmRentalSection179OtherReturnTest).
- **Casualties (2026-12-14, V761):** personal and business casualty items are entered only on Something was damaged or stolen
  (business-casualties-*). A row is an item; its event's answers are copied on every item of the event (the UI groups rows by them).
  usedIn = personal -> Form 4684 Section A via PersonalCasualties (in memory into the old Standard-or-itemized casualty keys;
  additionalCasualtyEvents rows carry extra items in casualtyEventItems); every other use -> Section B as before. A personal item needs
  a declared-disaster answer when it has figures (blank stops the return, FORM_4684_BUSINESS_CASUALTY_INCOMPLETE). Never read personal
  casualty figures from the saved Standard or itemized deductions form - they are not saved there any more. A jointly owned personal
  item (ownedWithSpouse) is entered once; on a separate return PersonalCasualties halves it and MfsFormScoper adds the other spouse's
  joint items (PersonalCasualties.forSeparateReturn). Section A gains honour a personal item's section 1033 replacement cost.
- **Combat pay (2026-12-15, V757 / V765):** a what-if over a saved answer (work it out both ways) never saves: the backend prepares
  the return with the answer stood in for (CombatPayCompare - a ComputeState.local() stand-in read where the answer is read) and returns
  the figures; two people's answers are stood in together (runPairs) and neither is saved. Form 1040 line 1i: elected AND code Q above
  zero on that person's Forms W-2, else blank (never 0). A Form W-2 belongs to a person by the employee SSN only; a blank number on
  either side matches nobody. Combat pay counts for Form 2441 only from that person's Form W-2 box 12 code Q; nothing is typed. Every
  child's age on the earned income credit follows the January 1 rule when a full date is known. "Did you serve in a combat zone": a
  qualified hazardous duty area counts as a combat zone (Public Law 104-117); only direct support from outside a combat zone, in an
  area with no combat zone tax benefits, is a No.
- **Schedule H (2026-12-15):** a filed Schedule H (line A, B or C Yes) must carry the EIN (9 digits) or "Applied For" with the date
  applied - SCHEDULE_H_EIN_MISSING, cannot be overridden; never accept an SSN in its place. Line C: $4,000 or more of cash wages paid in
  the year to employees line C counts (not a spouse / child under 21 / parent) proves a quarter of $1,000 - a No is a stop that cannot be
  overridden (SCHEDULE_H_QUARTER_ANSWER_CONFLICT), not silently rewritten. On a joint return there is one screen on the Family Head
  tab; the spouse whose EIN it is owns the copy (a jointly issued EIN -> the primary); at most two Schedules H. All Schedule H flags
  open schedule-h-taxpayer. Every e2e or scenario seed that files a Schedule H carries employerEin.
- **Health savings account (Form 8889) - 2026-12-15 (V766):** Schedule 1 line 13 has ONE source, Form 8889 line 13 of each person
  (HsaMsaRules.hsaDeduction); no screen takes a typed HSA deduction. Part I is worked out in Form8889Limit, Part II inputs in HsaPayouts -
  not in TaxReturnComputeService. The limit is always the Line 3 Limitation Chart month by month; "eligible all year" (the last-month
  rule, or all year with a change) compares the chart with the December 1 limit and takes the greater. Spouses with separate HSAs share
  only the family limit of the months either had family coverage. An exception to the 20% tax that comes from a statement (Form 1099-SA
  code 3 or 4, an inherited account) covers only that statement's amount. A screen never fills a box from a statement and then saves it
  as if typed when the return makes the same fill itself: show it read-only with Change. An answer about ONE statement is saved on the
  statement and asked under its boxes.
- **U.S. territories (2026-12-15, V767):** territory rules live in TerritoryScreen (backend) and utils/territory-income-screen.ts (UI)
  and must say the same thing: American Samoa excludes only with "resident all year" = Yes; Puerto Rico also for the part of the year
  before moving away after at least 2 years there (Pub. 570 ch. 1); Guam, the Northern Mariana Islands and the U.S. Virgin Islands never
  exclude - a full-year resident files with the territory and the return stops. A new consumer asks TerritoryScreen.excludes /
  excludedTotal / excludedGross, never the raw keys. Excluded territory income has two totals: NET (Form 4563 line 15 - MAGI add-backs,
  Schedule SE) and GROSS (Pub. 570 ch. 4 deduction share); never use one for the other. A new territory wage statement reuses
  se_w2_territory: add its id to the CHECK constraint in the same migration and to every list named in the build notes.
- **Interest income / Schedule B (2026-12-15, V770):** subtractions under the line 1 subtotal are pooled for the return and floored once
  (InterestScreenRows.pool) - never per person - and print under the IRS names only ("Nominee Distribution", "Accrued Interest", "ABP
  Adjustment", "OID Adjustment", "U.S. Savings Bond Interest Previously Reported", "Frozen Deposits"). A Schedule B line 1 row is a
  payer's name, never "Taxpayer ..." / "Spouse ...". Part III is asked once per return as explicit Yes / No; a blank is never turned into
  "No" by the screen or the return. **e2e seed default (accepted at the merge):** savePersonalFormApi answers Part III No / No on an
  interest-income seed that answers the interest question and says nothing about Part III (as the backend unit-test fixture does); a spec
  about the blank passes the keys as null. An adjustment that belongs to one statement is asked under that statement's boxes and saved
  on the statement row.
- **IRA, student loan and other deductions (2026-12-15, V768):** nobody types Schedule 1 line 20. IraLine20 works it out from
  traditionalIraContributionAmount; "iraDeductionLine20" / "iraDeductibleMost" are in-memory keys only. A test or spec gives the
  contribution, never a deduction. Form 8606 line 1 is measured from the smaller of the yearly limit, the compensation and the
  contribution; the part over the limit is an excess for Form 5329, never basis. The compensation the cap reads is IraExcessCompensation
  (after the Form 2555 reduction). Covered by a plan = the screen's answer, OR a Form W-2 with box 13 checked, OR a Schedule 1 line 16
  amount. Lines 18, 24f and 24j have one source each (statements; Form W-2 box 12 code H; Form 2555 line 50); no screen takes a typed
  amount for them. A field shown on a screen other than the one that saves it (jury pay given to an employer, on Other income) is written
  by reading the owning form, changing the one key and saving it back - only when it changed.
- **IRA withdrawals (2026-12-15, V771):** Form 8606 line 1 is never a typed fact: it is IraLine20.MOST less the final Schedule 1
  line 20; the amount typed on IRA withdrawals is the choice not to deduct, between the part the income limit leaves undeducted and the
  contribution. A test or seed that wants basis without a contribution uses line 2 (basisPrevFromPriorYear8606Line14). Schedule 1 line
  20 and the IRA lines need each other: IraDeductionPass works the return out once more with the deduction fixed when the final
  deduction moves line 4a / 4b or the early-distribution tax (pass state in ComputeState.local, so a separate-return leg or a
  dependent's own return worked out in between starts clean). Per-statement answers are statementAnswers rows keyed by the
  statement's entryId (the statement entry's id); the four person totals are their sums. A statement the IRS asks for is written by the
  return (IraStatements, RmdPartIX) - no screen asks whether it was "prepared". A plan's and the IRAs' required minimums are separate on
  Form 5329 Part IX. A returned contribution is entered once, on the deductions screen; the December 31 value once, on IRA withdrawals.
- **Form 6252 (2026-12-15, V769):** line 19 is carried to SIX decimal places (tests pin "0.550000"). A sale paid over several years
  that is entered on Sale of business or rental property is read from THAT sale (InstallmentLinkedSale). Next year's figures come from
  the record the worked-out return keeps (InstallmentCarry, kind "i6252"); a typed value on the row wins, and the screen must not prefill
  "payments before" or the profit share when a record exists. Deemed payments go into the record's "ahead"; later real payments count
  only above it. A blank "paid this year" is not 0: it stops the return (can be overridden).
- **Property swaps (Form 8824, 2026-12-15, V772):**
  - Every blocking flag raised in Form8824Compute / ExchangeMethod / ExchangeBlanks that leaves the exchange out of the return must be
    in NonOverrideableFlags (LikeKindExchangeReview2026Test scans the source). A new one says "open the Property swaps ... screen".
  - A like-kind exchange is tied to the asset given up by linkedAssetKey = the asset row's assetKey (AssetKeys keeps keys across saves).
    Every writer of depreciation-asset-* must send each row's assetKey back. Never match an exchange to an asset by description when a
    key is present.
  - The linked asset is dated disposed only in the copy the return reads (LikeKindAssetLink, like CasualtyDisposedAssets); the saved
    asset is not changed. Next year's depreciation carry drops last year's linked assets (UI: exchangedAssetKeys).
  - A carried-over row (likeKindCarryoverBasis) holds the date received in dateAcquired; in that year its depreciation is the year's
    amount x (12.5 - month) / 12 (mid-month), the mirror of the disposal-year fraction.
  - "Add the property received" writes the layers the worked-out Form 8824 carries (Form8824.screen.received.layers); the screen does
    not work out a basis itself.
  - A blank value received, adjusted basis or business-use depreciation on an exchange is not 0. Test seeds: a delayed exchange needs
    exchangeMethod, a business exchange needs depreciationAllowed (0 for land).
  - Form 6252 row of an exchange note: selling price = the boot before exchange expenses, expenses on line 11.
- **Form 2555 pay is two amounts (V773).** `foreignWagesOnW2Amount` must be covered by the person's wage income on the return
  (Form2555WagesInIncome: Forms W-2 box 1 by box a, Form 4852 line 7a, foreign-employer rows of Other pay that counts as wages);
  `foreignWagesNotOnW2Amount` goes to Form 1040 line 1h once. Never read either key directly for a Form 2555 figure - read the pay
  through `Form2555WagesInIncome.pay(bare)` on answers that went through `TaxReturnComputeService.foreignEarnedIncomeBareKeys` (it caps
  the first amount at the wage income the return holds). A test or seed that types foreign wages must also seed where they are in income.
- **Whose Form W-2 for Form 2555: one rule on both sides** - backend `Form2555WagesInIncome.owner`, UI `form2555W2Owner`. Box a decides;
  no usable number is the Family Head's only when the return has no spouse number; otherwise the return stops and asks for the number.
  Change both together.
- **A blank choice is never an election.** `Form2555Build.claimsFeie` is true only for a saved Yes; every Form 2555 seed (unit and e2e)
  must answer `claimsForeignEarnedIncomeExclusion`, and a physical presence seed needs `ppFullDaysAbroad` or trips with dates and a
  12-month period (365 days, 366 with a February 29 inside).
- **A business abroad has no QBI.** A Schedule C business / QJV half / Schedule F farm with `foreignSourceIncome` Yes is left out of the
  QBI activities (`ForeignBusinessQbi`); its share of the half-SE / line 16 / line 17 deductions stays with it.
- **One list for the Form 2555 localities' countries.** The backend's `Form2555Locality.countriesOf` (aliases + Hong Kong / Gibraltar) is
  sent as reference data `FOREIGN_HOUSING_LOCALITY_COUNTRIES`; the UI's built-in copy in `data/foreign-housing-localities.ts` is a
  fallback only - a new alias goes in both, and both pin the same table in their tests.
- **"Compare the two choices" never saves**, and a screen must not blank answers that a what-if comparison or a later change of mind
  needs just because their card is hidden (normalizeForSave keeps the test / residence / where-you-lived answers while the pay is kept
  taxable). A comparison row whose form is stopped shows the stop, not amounts.
- **New printed Form 2555 values go in `out_form_2555.general_info`** (line10Ended, line13a / line13b, line17, line18Note, line19,
  line20a / line20b as printed, revocation) - no output column per printed line.
- Form 8611 (2026-12-15): a Schedule K-1 recapture code is read by Form8611K1 - never ask for the amount a second time. New codes
  go in Form8611K1.collect AND utils/lihc-recapture-screen.ts K1_BOXES (the screen's note, the sidebar pointer).
- Form 8611 runs BEFORE Form 3800 in TaxReturnComputeService: Form8611Carry.cut takes line 9 + line 13 out of the carryforward
  rows first, and carryLine15 adds line 15 to next year's total and rows together. Do not move it back after Form 3800.
- A Form 8611 building needs, to compute without a stop: address, BIN, date placed in service, fromK1, interest (0 allowed) and,
  on a K-1 building, largePartnership or K-1 codes of one kind. Every Form 8611 stop is in NonOverrideableFlags.
- A flag raised withFormId must not have a semicolon inside its `new TaxReturnFlag(...)` expression before `.withFormId(` -
  FlagFormLinksDriftTest reads only up to the first semicolon (join lists with a variable separator).
- The Form 8611 screen adds nothing up: its amounts come from the last worked-out return; the list of blanks that stop the return
  is utils/lihc-recapture-screen.ts stillNeeded and must match Form8611Compute.compute.
- **A sale is entered on one screen; other forms read it (Form 8828, 2026-12-15).** A form that needs the figures of a sale (date,
  price, expenses, basis) reads the row of the screen that owns the sale and shows them read-only with a link; it asks them itself only
  when no such row exists. The owning screen wins a disagreement, with a note. A statement is matched by address only - never "the only
  statement". (`Form8828HomeSale`, `utils/mortgage-subsidy-screen.ts`.)
- **A blank is never a zero in a tax (Form 8828).** A line the tax is multiplied by (lines 19 and 20) or subtracted from (lines 9 and
  12) stops the return when blank; the worked-out result is null, not 0, until it is typed. Ask for it only on the path the form
  reaches ("stop here" lines end the requirement).
- **Nothing is printed past a form's "stop here"; a loss is printed the way the line's label shows it** ("Gain or (loss)" -> parentheses).
- **A percentage or table the IRS says comes from a third party's notice is checked against the law only as a warning.** Quote the
  statute in the code comment with the date it was read; the typed figure is used.
- **Flag code literals.** The message lints find a non-overrideable flag only as `new TaxReturnFlag("CODE", ..., true)` with the code
  written out, and `FlagFormLinksDriftTest` reads a flag expression up to its first semicolon - keep a "; " separator out of the
  expression (build the list in a variable first), or `.withFormId(...)` is not seen.
- **Form 4972 (2026-12-15, V775):**
  - Form 4972 is worked out BEFORE Form 1040 lines 5a / 5b (`Form4972Compute.all`); a Form 1099-R taxed there is skipped by the pension loop (`Form4972OffLine5.skips`) and, with the 20% choice alone, only box 2a - box 3 (plus NUA Worksheet line F) is put back. Never add a lump sum to the pension lines and subtract it afterwards.
  - The Form 4972 amounts always come from the chosen Form 1099-R; the screen saves no copy of a statement box. The annuity value box holds box 8a as printed - only the calculation divides by box 8b, once.
  - Form 4972 line 5a applies only to a payout that is not a beneficiary's, line 5b only to a beneficiary's; ask each only then.
  - A Form 1099-R that `IraDistributionRouting.isIra` puts on lines 4a / 4b can never be on Form 4972 - use that one test wherever a statement is offered or checked for it.
  - A "show the result each way" comparison works from the saved answers through a stand-in on COPIES (`ComputeState.local()`), saves nothing, pre-sets nothing, and has a test that the saved forms are unchanged afterwards.
- **Medicaid waiver (2026-12-15, V777):**
  - A row that comes from a tax statement holds a link to its statement entry (`sourceStatementEntryId`) and is worked out from the
    statement, not from a typed copy of its boxes. What is typed on the row can never be more than the statement shows: over it, the
    return stops (cannot be overridden) and uses the statement's amount. Statement ids are per form - match (source type, id), never
    the id alone (MedicaidWaiverRows, MedicaidWaiverRowAmounts; Form 8919 rows V599).
  - Rows that an opening answer hides are not read by the return - by any reader. Every reader of a screen's rows goes through one
    "rows that count" function (MedicaidWaiverRows.active).
  - A what-if comparison works the return out in memory with a stand-in registered as ComputeState.local() (pass state - a nested
    compute of another return must not see it), replaces only the one answer in a COPY of the form, takes the screen's own copy in
    the request body and saves nothing. It uses the same paid-access check and one-at-a-time rule as /compute.
  - A screen may start rows from statements only on its first visit (nothing saved for the screen yet). After that a removed row
    stays removed; the statement is offered as a fact with an Add button.
  - Medicaid waiver pay left out of income is not compensation for a deductible IRA contribution and raises the limit for a
    nondeductible one (Pub. 590-A, "Difficulty of care payments"; IraDifficultyOfCare).
  - The IRA deduction (IraLine20) reads IraExcessCompensation's deductible figure ([2] / [3]: less the waiver pay left out of
    income inside box 1); the contribution limit ([0] / [1]) adds the excluded pay outside box 1. Both after the Form 2555
    reduction and before the spousal step.
- Low-income housing credit (2026-12-15): Schedule K-1 codes C / D (1065 box 15, 1120-S box 13) and 1041 box 13 code C are read
  ONLY by LihcK1 - never add them back to K1PartIIICredits.LINES (the credit would be counted twice). A new code goes in LihcK1.rows
  AND utils/lihc-credit-screen.ts K1_CREDIT_BOXES (the screen's rows, the sidebar pointer).
- Order in TaxReturnComputeService: Form 8611 (Form8611Shared.withBuildings -> Form8611K1.withK1 -> compute), Form8611Carry.cut,
  Form8586Compute.join (this year's line 4d row), Form3800Carryforward.plan, Form 3800. The line 4d row must join after the cut and
  before the plan. Form8586Compute.finish runs after Form 3800 (it reads what line 4d used).
- Passive credits: one figure, Form8834Release.taxOnNetPassiveIncome, is Form 8582-CR line 6 for every passive credit. The
  low-income housing credit takes its special allowance (line 35) BEFORE the line 6 room; Form3800Carryforward.passiveAllowed leaves
  the allowance part out. If a rental real estate credit with active participation (Part II) or a rehabilitation credit (Part III)
  is ever added, LihcPassiveAllowance line I and Form8582CrCompute lines 16 / 30 / 31 / 32 must take them.
- A passive low-income housing credit that is not allowed is NOT a general business credit carryforward: it is kept as
  lihcPassiveUnallowed and comes back as Form 8582-CR line 3b. Only the part allowed and not used against tax becomes a 4d row.
- The Low-income housing credit screen adds nothing up: its result line reads the lihcResult record and Form 8609-A line 18 of
  the last worked-out return; the list of blanks that stop the return is utils/lihc-credit-screen.ts stillNeeded and must match
  Form8609ACompute.building.
- The shared building record is pf_lihc_building. A building you own is linked to the pay-back card by its building identification
  number (lihc_building_bin), never by row id (the mapper re-inserts the rows on every save).
- Worked-out decimals on Form 8609-A (lines 2, 9, the line 14 decimal, Line 11 Worksheet line 4) are carried to four places, as the
  instruction's own 0.0813 / 3 = 0.0271; a typed percentage keeps its places.
- generate-semantic-from-map.js: a Yes / No radio group that is ONE PDF field with two unnamed boxes takes a LIST in the map
  (["itemC_yes", "itemC_no"]) - one CSV row per box. Both generators read USTAX_IRS_FORMS_DIR / USTAX_PDFS_DIR / USTAX_UI_DIR.
- A migration after V467 uses DEFAULT NOW() for TIMESTAMPTZ (TimestamptzDefaultMigrationTest).
- Other pay / Other income (2026-12-15): a typed box next to a figure the app works out from statements is a TOTAL that is never below the statements (8b, line 7, 8v) or is not used
  at all when the worked-out figure exists (8q, 8d/8e/8f); it never adds on top silently. A typed line 4 next to a worked-out Form 4797 stops.
- A Form 1099-MISC box 3 lands on its own Schedule 1 line once, by the statement's "What is this?" answer (box3Kind); typed 8g / 8i / 8m are
  income with no form.
- Form 1099-R questions that route a payment to line 1h are asked per statement on the Pensions screen (a dependent: on the dependent's Other pay
  screen); the answers stay on the other-earned-income form. The public safety officer exclusion is asked once (Pensions) and shared ($3,000
  per person, line 1h first).
- Per person on a joint return: corrective-distribution netting, insolvency (Pub. 4681 Example 3), a typed line 1.
- Other taxes (rare cases): return-level items (Form 8960 lines, Schedule 2 rows / 13z list, education credit recapture) come from the
  Family Head's copy only on a joint return (Line16TaxForms.RETURN_LEVEL_KEYS); never sum, OR or coalesce them with the spouse's copy.
  A spouse copy holding them raises OTHER_TAXES_SPOUSE_COPY_NOT_USED. Per-person items: 962 (worked out per copy, Section962Tax),
  PFIC funds, Form 8978, 965(i), Form 1062 (answers from electing copies, a No wins).
- A new Schedule 2 line typed on that screen = a new Kind in Schedule2LineRows.KINDS + SCHEDULE_2_KINDS (UI) - not a new column.
- An "Or:" box that gives way to detailed inputs must be named (screen note + advisory), never dropped silently.
- Schedule 2 line 13h: never let a typed amount replace the 20% worked out from code Z / box 15. The typed row is only the section
  409A interest, and it is added.
- Pensions (2026-12-15): a pension Form 1099-R's answers are per statement (statementAnswers rows on the pension form; its worksheet is the stream row with
  form1099RId = that statement). Nothing person-wide reduces a statement's taxable amount or its Form 5329 base.
- A direct rollover (code G / H) is a rollover by its code; code G with box 2a > 0 is a rollover to a Roth (taxable). A rollover's Roth
  part is inside the rollover - never subtract it twice.
- A pension code 1 / S owes the 10% unless an exception is chosen on its card - no question, no stop. A stop whose override would drop
  a tax is not overridable (FORM5329_REQUIRED_FOR_EARLY_DISTRIBUTION).
- A blank box 2a is never silently fully taxable: the card must say the cost (worksheet) or "nothing paid in".
- The plan and IRA required-minimum waivers share one reason (rmdWaiverReason on the IRA form); no explanation is ever written for
  the filer.
- The public safety officer exclusion reduces only line 5b or line 1h - never a Form 4972 amount.
- A pick list / card list shows only the statements the screen owns (IraDistributionRouting.isIra mirrored in the UI).
- Rental property and royalties (2026-12-15): Schedule E line 22 is each property's Form 8582 Part VIII allowed loss even in a profit year
  (i8582 p.15); a home used personally prints the Worksheet 5-1 allowed amounts (Pub. 527 lines 2e / 4f / 6e - RentalHomePrint). A blank
  active participation with a loss or a carried loss, and a blank "how entered" with personal-use days, are non-overrideable stops
  (RentalRequiredAnswers - the Form 4835 line A rule). The day counts alone decide a 280A home (no below-market answer). The QBI safe
  harbor is per property (`qbiSafeHarbor`, RentalSafeHarbor): royalties, homes used personally and self-rentals never count; the screen-
  level `claims199aRentalSafeHarbor` is legacy (read only to fill blanks). An installment sale releases suspended losses by the Form 6252
  ratio (RentalInstallmentRelease). Statements attached to Schedule E travel as `statement_*` keys in the Schedule E fields and are
  printed after the form.
  Worksheet 5-1 line 2d (advertising, commissions, management fees) comes off the rent before the line 4 limit and prints in full
  (RentalHomePrint.direct / DIRECT_LINES).
- Self-employment special cases (2026-12-15): a carryover that belongs to an activity (Form 6198 at-risk, per business and per farm) is typed only on that activity; a household total
  is shown read-only and last year's total is bridged in memory only while no activity of either spouse has its own amount (a 0 counts).
- A household amount (Form 4562 line 10, the section 179 carryover) has ONE box, on the Family Head's copy (each spouse's own copy only on
  separate returns); the return never adds two copies.
- An approval that belongs to the person (Form 4361) asked on several businesses: any Yes is the approval, answers that differ stop the
  return (not overrideable), a blank is not an answer.
- Pay that is Schedule SE line 2 but wages (minister's salary and housing, foreign-government pay) is never business income: it takes no
  share of the half SE tax off QBI / the SE retirement limit and is outside the optional methods' "net nonfarm profits" test.
- A Form W-2 with box 1 but no social security or Medicare wages points to "Self-employment tax: special cases" until it is chosen there or
  the screen is answered No.
- A home used personally (Pub. 527 Worksheet 5-1): lines 2a-2d are deductible in full even above the rent (line 2e); only line 4
  and line 6 amounts are limited, so a line 2 excess is a Schedule E loss (not passive - i8582). Never floor the home's net at 0.
- Social Security (2026-12-15): lump-sum election: never chosen for the user - the screen shows both results (SsLumpSumChoice) and the saved
  electsLumpSumElectionMethod is the choice; the election is used only when it lowers line 6b (Pub. 915).
- Pub. 915 Worksheet 2 / 3 run once per earlier RETURN (SsLumpSum.groups): same year + joint that year, else same year + person.
  Years 1984 - last year only; before 1994 = Worksheet 3. A blank earlier filing status is this year's; a blank "left out" is 0.
- The Pub. 590-A IRA phase-out runs whenever a covered person claims a deduction, Social Security or not (never gate it on 6b).
- A Social Security repayment over $3,000 is deducted only for the part included in an earlier year's income (refigure), or
  taken as the section 1341 credit - never the full excess by default, never both.
- Form SSA-1099 / RRB-1099 box 2 is required: a statement with an amount and no SSN belongs to nobody and stops the return; never
  assign it to the Family Head.
- A Social Security repayment on a joint return after separate earlier returns is refigured per spouse (share by each one's
  negative box 5), each on that spouse's own earlier figures; one remedy per share.
- Territory joint return (N-60 (a), 2026-12-15): with exactly one spouse a full-year Guam / CNMI / USVI resident, the return compares each
  spouse's AGI from that spouse's own separate-return view (community property off, the resident's income from everywhere counted); the
  resident's GREATER AGI stops the return (file with the territory); equal or smaller -> the U.S. joint return. The views run only in that
  case (TerritoryJointAgi, once per pass).
- IRA prior-year excess (N-62 (e)): the absorbed part (smaller of Form 5329 line 10 and line 9 less lines 11 and 12) is added to the
  worksheet's contribution line - never typed by the user; the worksheet limits and the phase-out then decide the deduction.
- Line 24f (N-62 (f)): 25% of the box 1 pay of ALL the person's Forms W-2, then $7,000.
- One-rollover rule (N-63 (i)): the saved Yes / No decides; No never reads a leftover earlier date; Yes needs both dates (a stop
  otherwise).
- Medicaid waiver rows (N-66 (j)): a row with source Form W-2 / 1099-MISC / 1099-NEC must carry sourceStatementEntryId; e2e seeds must
  seed the statement and link it.
- Unit tests that call a pass-state helper outside a compute (Form2555WagesInIncome.measure, IraDifficultyOfCare.note*) wrap it in
  ComputeState.isolate() / restore() - a leftover value broke Form2555LocalityTest when run after it.
- A blocking message must not contain ";" before its .withFormId( - FlagFormLinksDriftTest reads the statement only up to the first
  semicolon.
- Territory joint return (N-60 (a), 2026-12-15): with exactly one spouse a full-year Guam / CNMI / USVI resident, the return compares each
  spouse's AGI from that spouse's own separate-return view (community property off, the resident's income from everywhere counted); the
  resident's GREATER AGI stops the return (file with the territory); equal or smaller -> the U.S. joint return. The views run only in that
  case (TerritoryJointAgi, once per pass).
- IRA prior-year excess (N-62 (e)): the absorbed part (smaller of Form 5329 line 10 and line 9 less lines 11 and 12) is added to the
  worksheet's contribution line - never typed by the user; the worksheet limits and the phase-out then decide the deduction.
- Line 24f (N-62 (f)): 25% of the box 1 pay of ALL the person's Forms W-2, then $7,000.
- One-rollover rule (N-63 (i)): the saved Yes / No decides; No never reads a leftover earlier date; Yes needs both dates (a stop
  otherwise).
- Medicaid waiver rows (N-66 (j)): a row with source Form W-2 / 1099-MISC / 1099-NEC must carry sourceStatementEntryId; e2e seeds must
  seed the statement and link it.
- Unit tests that call a pass-state helper outside a compute (Form2555WagesInIncome.measure, IraDifficultyOfCare.note*) wrap it in
  ComputeState.isolate() / restore() - a leftover value broke Form2555LocalityTest when run after it.
- A blocking message must not contain ";" before its .withFormId( - FlagFormLinksDriftTest reads the statement only up to the first
  semicolon.
- Territory joint return (N-60 (a), 2026-12-15): with exactly one spouse a full-year Guam / CNMI / USVI resident, the return compares each
  spouse's AGI from that spouse's own separate-return view (community property off, the resident's income from everywhere counted); the
  resident's GREATER AGI stops the return (file with the territory); equal or smaller -> the U.S. joint return. The views run only in that
  case (TerritoryJointAgi, once per pass).
- IRA prior-year excess (N-62 (e)): the absorbed part (smaller of Form 5329 line 10 and line 9 less lines 11 and 12) is added to the
  worksheet's contribution line - never typed by the user; the worksheet limits and the phase-out then decide the deduction.
- Line 24f (N-62 (f)): 25% of the box 1 pay of ALL the person's Forms W-2, then $7,000.
- One-rollover rule (N-63 (i)): the saved Yes / No decides; No never reads a leftover earlier date; Yes needs both dates (a stop
  otherwise).
- Medicaid waiver rows (N-66 (j)): a row with source Form W-2 / 1099-MISC / 1099-NEC must carry sourceStatementEntryId; e2e seeds must
  seed the statement and link it.
- Unit tests that call a pass-state helper outside a compute (Form2555WagesInIncome.measure, IraDifficultyOfCare.note*) wrap it in
  ComputeState.isolate() / restore() - a leftover value broke Form2555LocalityTest when run after it.
- A blocking message must not contain ";" before its .withFormId( - FlagFormLinksDriftTest reads the statement only up to the first
  semicolon.
- Territory joint return (N-60 (a), 2026-12-15): with exactly one spouse a full-year Guam / CNMI / USVI resident, the return compares each
  spouse's AGI from that spouse's own separate-return view (community property off, the resident's income from everywhere counted); the
  resident's GREATER AGI stops the return (file with the territory); equal or smaller -> the U.S. joint return. The views run only in that
  case (TerritoryJointAgi, once per pass).
- IRA prior-year excess (N-62 (e)): the absorbed part (smaller of Form 5329 line 10 and line 9 less lines 11 and 12) is added to the
  worksheet's contribution line - never typed by the user; the worksheet limits and the phase-out then decide the deduction.
- Line 24f (N-62 (f)): 25% of the box 1 pay of ALL the person's Forms W-2, then $7,000.
- One-rollover rule (N-63 (i)): the saved Yes / No decides; No never reads a leftover earlier date; Yes needs both dates (a stop
  otherwise).
- Medicaid waiver rows (N-66 (j)): a row with source Form W-2 / 1099-MISC / 1099-NEC must carry sourceStatementEntryId; e2e seeds must
  seed the statement and link it.
- Unit tests that call a pass-state helper outside a compute (Form2555WagesInIncome.measure, IraDifficultyOfCare.note*) wrap it in
  ComputeState.isolate() / restore() - a leftover value broke Form2555LocalityTest when run after it.
- A blocking message must not contain ";" before its .withFormId( - FlagFormLinksDriftTest reads the statement only up to the first
  semicolon.
- 403(b) minimums are combined (i5329 Part IX Tip): the cards answered "Is this a 403(b)?" Yes and the 403(b) part of the paid-nothing
  balance (rmdPaidNothing403bBalance, capped at that balance) are one group - minimums added, the cards' payments counted up to the
  group total. Every other employer plan's minimum is met only by that plan's own payments.
- An answer asked on one screen but saved on another person's form (jury pay given -> income adjustments) is written by reading that
  form, changing the one key and saving it back; a dependent's copy is the dependent's entry of the envelope, the other entries sent back.
  The owning screen hands the key back untouched on its own save.
- A screen of rare items is listed in production only from the statements those items come from (pointer or STATEMENT_SCREENS), never
  for everyone.
- Passive credits (2026-12-15, N-67): the part of a passive Schedule K-1 credit not allowed is SAVED - the housing credit (4d) as
  lihcPassiveUnallowed (next year's Form 8582-CR line 3b), every other line as passiveCreditUnallowed (PassiveCreditCarry: next year a
  passive row of its line on general-business-credit-{owner}, in memory under priorUnallowedPassiveCredits; Form3800Carryforward.plan
  adds it; a typed passive row of the same line wins). A new passive Part III source must fill Credit.passiveBefore / passiveAllowed
  and, if it is a K-1 code, be in PassiveCreditCarry.codesOf.
- Carry records that belong to a person carry "owner" ("taxpayer" / "spouse"; "both" for a low-income housing building of both spouses
  or whose owner a joint return did not ask). PriorReturnOfThisReturn.remap keeps "both" on every return; an owner-less record is
  dropped by a separate return reading a joint one - so never write a person's carry without an owner.
- Form 4972 line 11 is read only from the statements (box 8a, combined entries added); currentActuarialValue is not read.
- Form 8611: a building you own is always picked (lihcBuildingBin); a typed-address owner card stops the return.
- Form 8828: the recapture period ends the day AFTER the 9th anniversary of the closing (section 143(m)(2)(B)).
- Form1099SShare applies the share on every filing status; only the other spouse's statement is separate-return only.
- Form 8582-CR is printed for any passive credit; lines 6 and 35 refigure line 16 by ITS method at the lower taxable income
  (PassiveCreditTax -> Form1062Compute.taxWithoutGain) - never call TaxRateSchedules.tax2026 directly for a passive-credit tax.
- A home given up in a like-kind exchange is reported once, on Form 8824: ExchangeHomeTests.withoutSwappedHomes drops the matching
  Sale of your home row from Schedule D; the section 121 tests come from that row, else from the swap's own dates (V788).
- Section 121 full exclusion = HomeSaleFollowUps.section121Eligible (2-of-5 met AND no gain excluded on another home in the 2 years
  before); Sale of your home and a swapped home both use it - never write the test a second time.
- The reduced section 121 maximum has one implementation: HomeSaleFollowUps.reducedMaximum / reasonQualifies (Sale of your home and
  swapped homes). Form 3800 carryforward rows carry an `owner`; bridge-seeded rows carry `carriedIn` and never count as typed.
- An output (worked-out) column on out_form_1040 is not a saved answer: tac_form8621_fund_taxes_json holds each PFIC fund's line 16e
  (1291TAX) for the read-only note on its card, matched by card index AND name.
- Schedule 1 line 24b is capped at the SAME person's line 8l (not the household's). A rollover from an IRA into an employer plan is not
  limited by the one-rollover-per-year rule (only IRA-to-IRA is). A dependent's plan waiver reason lives on the dependent's Pensions copy;
  Family Head / spouse keep the single reason on IRA withdrawals. Person-wide pension keys (PensionCards.GONE) must never be read again -
  use the card rows / annuityStreams.
- A treaty pension comes off line 5b only when savingClauseException is Yes (Pub. 54, Saving clauses). A dual-resident
  claiming nonresident status under a treaty is a stop that cannot be overridden (Form 1040-NR is out of scope). A flag message must
  not contain ';' before its .withFormId (FlagFormLinksDriftTest stops at the first ';'). A non-overrideable code is constructed with
  its literal string (NonOverrideableFlagMessagesTest).
- Form 4137 line 10 (2026 instructions): government-employee tips subject only to the 1.45% Medicare tax (medicareOnlyGovernmentTips)
  come off line 6 only for the comparison with line 9; line 6 and line 12 keep the full amount, and the amount is written in as
  "1.45% tips" beside line 10 (Form4137.line10MedicareOnlyTipsWriteIn, V796).
- A dependent's own-return screen that can only apply with a statement (Tips: a W-2 showing tips; Form 8919: a Form
  1099-NEC/MISC) is listed only with that statement or saved answers, and stays reachable from its tick on Jobs and wages.
- A dependent's own copy of a taxpayer screen reuses the component with [dependentId] and an -dependent envelope form id.
  The mapper saves one row per dependent (dependent_id), and compute reads it through DependentLine1Forms into the -taxpayer slot.
  Never copy compute.
- A dependent who is not your/your spouse's child (Form8814Parent.parentsChild false; a blank relationship counts as your
  child) uses figures typed on kiddie-income-dependent for Form 8615 lines A-C/6/7, never your return (i8615). Two screens share
  pf_kiddie_income: each saves by a fresh read and merge.
- A Liquibase formatted-SQL comment line must not begin with a directive word ("-- property", "-- comment", "-- rollback", ...):
  V798 failed to start on "-- property (Form 4797 ...)" (2026-12-19). Reflow the comment.
