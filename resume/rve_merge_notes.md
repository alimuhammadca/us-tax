# rve merge notes (second review round, builder rve) - stopped at a safe point on the coordinator's request

## Before merging
- Migration **V791** (`V791__swap_home_reduced_exclusion_reason_and_pfic_fund_taxes.sql`, registered after V789 in db.changelog-master.xml - expect a
  conflict with the other builder's V790 line there; keep both):
  - 791.1 NEW SAVED FIELD (approved): `pf_like_kind_exchange_item.home_reduced_exclusion_reason VARCHAR(20)` (entity `homeReducedExclusionReason`).
  - 791.2 OUTPUT column (not a saved answer - please confirm acceptable): `out_form_1040.tac_form8621_fund_taxes_json TEXT` (per-fund 1291TAX).
- TaxReturnComputeService touched only by one-line call sites (+ one block moved OUT to HomeSaleFollowUps.reducedMaximum). Constant pool was 31,278
  before; ConstantPoolTest passes after all items.
- New endpoint POST /api/tax-return/se-optional-method-choices (TaxReturnResource), same requirePaidAccess + OneComputePerAccount as /compute.
- Files outside the screens: Form2555Currency.apply chain (+SeOptionalMethodChoice.apply), Form3800Carryforward.Row gained an `owner` component
  (4-arg constructor kept), PassiveCreditCarry (seeded rows no longer count as "typed"), TaxAndCredits model, Form1040OutputMapper,
  flag-form-links.ts (2 rows), tax-return.service.ts (one method).

## Commits
- be screen-rve: dac68d62d (A14), 189974f12 (Q5), ee6723647 (N-80 (1)), e82dcc466 (N-80 (4)), 4925deb22 (N-76 compare), 66411f612 (WIP e2e spec)
- ui screen-rve: 8f4fd935 (CRP/AQ), aeba26a2 (flag links), a70d933f (Q5), cee83124 (N-80 (1)), a2f62fab (N-76 compare)

## Item status
1. N-73 Q5 - DONE. Form8621Funds records each card's line 16e ({copy, index, name, tax}) -> TaxAndCredits.form8621FundTaxes (Form8621Funds.attach,
   one line in computeLine16) -> saved (V791.2). Other taxes (rare cases) card shows "Worked out on your last worked-out return: $X (Form 8621 line
   16e ...)" read-only, matched by card index AND name (renamed/removed card gets none); Family Head copy, spouse copy on a joint return only.
   Tests: RvePficFundTaxesTest (2), output/Form1040PficFundTaxesPersistenceTest (1); Karma form-line16-tax.pfic-funds.spec (+2).
2. N-75 A14 - DONE (backend advisory, not a stop). RentsBelowStatements via Misc1099Income.checkRents: FORM_1099_MISC_RENTS_ABOVE_PROPERTIES /
   FORM_1099_MISC_ROYALTIES_ABOVE_PROPERTIES, overridable/advisory, withFormId rental-income-taxpayer|spouse; crop-share farm rental (Form 4835
   lines 1+6) counts with box 1. Text: "Your Forms 1099-MISC show $12,000 of rents (box 1); your properties show $10,000. The return uses the amounts on
   the properties (Schedule E line 3). If some rent is missing, open the Rental property and royalties screen and add it to Rents received on its
   property (or add the property); if a Form 1099-MISC is wrong or not yours, correct or delete it under Tax Statements." (royalties: same shape,
   box 2 / line 4). NOT done: no on-screen note on Rental property itself (the screen does not show flags; the checklist links to it).
   Tests: RveRentsBelowStatementsTest (3).
3. N-76 compare - DONE (backend + UI), not merged with other panels. SeOptionalMethodChoice (ComputeState.local stand-in, chained in
   Form2555Currency.apply); figures: EIC, ACTC, Schedule 3 line 2 care credit, Schedule 2 line 4 SE tax, total tax, refund/owed, methodRefused,
   blockingMessages. IRS quote (2026 i1040sse, checked in docs/books/2026/i1040sse.pdf): "Figure the EIC, ACTC, and child and dependent care credit
   with and without using the optional methods to see if the optional methods will benefit you." UI: "Show both results" under each optional-method
   question (farm only with a farm, nonfarm only with a business), sends the screen's copy + the prior-years answers, nothing pre-set.
   Tests: RveSeOptionalMethodChoiceTest (3: nothing saved + each column = real return once saved (SE tax 510 / 283 hand-worked); screen copy +
   refused method; stand-in cleared on failure); Karma form-se-tax-options.review spec (+1).
4. N-76 CRP / AQ - DONE (UI). k1HasCrp: K-1 (1065) box 20 rows 1-4 code AQ with amount > 0 (mirrors backend sumK1Box20CodeAq). Karma (+1).
   Open: not filtered by whose K-1 (as before).
5. N-80 (1) - DONE. Card question (select: change of place of work / health / unforeseen / None of these), shown after a Yes to the earlier-sale
   question OR when the swap's own dates fall short of 730 days (IRS 121(c) covers both); never required. ExchangeHomeTests.reduced uses
   HomeSaleFollowUps.reasonQualifies + reducedMaximum (block MOVED out of TaxReturnComputeService - Sale of your home now calls the same method) and
   JointHomeSaleMaximum on a joint return. New advisory FORM_8824_SECTION_121_REDUCED_EXCLUSION (not blocking). Pin: single, job move, owned/lived
   365 days -> 250,000 x 365/730 = 125,000; 200,000 entered -> line 25 305,000. Tests: RveSwapReducedExclusionTest (5); home-sale regressions pass
   (HomeSaleFollowUps, JointHomeSaleMaximum, Section121Override, Review26m-L, Review26u-W, PrincipalResidenceClosingDate). Karma like-kind (+1).
6. N-80 (4) - DONE. Form3800Carryforward rows carry `owner` (from the screen they sit on, or the row's own); nextYear() keeps it on the passive
   still-disallowed part; GbcPassiveOwners (called from importedPriorYearGeneralBusinessCredit, one line) remaps owners per source
   (PriorReturnOfThisReturn.remap) and, on a joint->separate pass, brings each spouse's owned passive rows in and holds only the owner-less rest
   (notice lists the rest). Also fixed: a bridge-seeded passive row no longer suppresses a PassiveCreditCarry record of the same line
   (seedRows marks `carriedIn`). Pin: joint 2025 800 (his) / 500 (hers) passive + 1,000 ordinary -> separate 2026: his 800, hers 500, held 1,000.
   Tests: RveGbcPassiveOwnersTest (3); Form3800*/Form8611*/GBC/Review26g/MorningReviewRvbPassiveCarry all pass.
   Gap: Form8611Carry adds "taken" passive rows without an owner.

## NOT run (stopped early)
- Guard set (BlockingFlagMessagesTest, NonOverrideableFlagMessagesTest, FlagFormLinksDriftTest, RequiredFieldErrorsTest, YearFreeFieldNamesTest,
  ScreenNamesDriftTest), FlagWordsGuardTest and the whole backend suite in chunks - NOT RUN. Run them after merge.
- UI: all-components + yes-no-guard + flag-form-links spec: 160 SUCCESS; screen specs above pass; ngc --noEmit: no errors (3 existing template warnings).
- e2e written, not run: e2e/tests/review2-rve-fixes.spec.ts (4 tests). Also run: other-tax-items-screen, medicaid-waiver-screen-review,
  lump-sum-screen, open-questions-b64-k1-crp-schedule-se, form4797-installment-likekind / like-kind swap specs, rental specs,
  nol/gbc carryforward bridge specs.

## Open questions (recommendations)
- Q1 N-80 (1): the days since the earlier excluded sale are not asked on the swap (no field beyond the one approved), so after a Yes to the earlier
  sale the reduced limit is not shortened by them (Sale of your home does the same with its date blank); the notice tells the user to lower the
  amount. Rec: add a date field if the owner wants it exact. Example: earlier sale 181 days before - true limit 61,986, app allows up to 250,000.
- Q2 N-73 Q5: is an OUTPUT column (V791.2) acceptable under "no saved field beyond the one approved"? Rec: yes (computed, not an answer).
- Q3 N-75 A14: also show the notice on the Rental property screen itself? Rec: yes later (UI-only, reuse statements read).
- Q4 CRP/AQ: filter K-1s by owner (recipient TIN)? Rec: yes, mirroring StatementRecipientMatch.

## Notes text (for the coordinator to write)
- history.md (top): "2026-12-16 Second review round, builder rve (V791): each PFIC fund card shows its worked-out 1291TAX (N-73 Q5); Form 1099-MISC
  rents / royalties above the properties - an advisory (N-75 A14); the SE optional methods worked out both ways before the choice, POST
  /api/tax-return/se-optional-method-choices (N-76); the CRP question only with a K-1 box 20 code AQ (N-76); the reduced-exclusion reason on a swapped
  home, the Sale of your home rule shared (N-80 (1)); the passive general business credit rows still not allowed carry an owner across a joint ->
  separate change (N-80 (4))."
- rules.md: "The reduced section 121 maximum has one implementation: HomeSaleFollowUps.reducedMaximum / reasonQualifies (Sale of your home and
  swapped homes). Form 3800 carryforward rows carry an `owner`; bridge-seeded rows carry `carriedIn` and never count as typed."
- outstanding.md: mark N-73 (4)/Q5, N-75 A14, N-76 leftovers (compare; CRP AQ), N-80 (1), N-80 (4) BUILT 2026-12-16 (rve, V791); new entry N-81
  "rve - what waits": Q1-Q4 above, Form8611Carry owner-less passive rows, guards/suite/e2e not run by the builder.

## PAUSED (merge agent, 2026-12-16, owner pause)
- State: NOT merged. Main trees are clean and match origin: be 8864a228, ui 271802ed. The rve cherry-picks were applied (no
  conflicts) and then undone; the stale rve classes and V791 were removed from us-tax-be/target. The screen-rve branches and
  worktrees (us-tax-be-rve 66411f612, us-tax-ui-rve a2f62fab) are untouched.
- Checks done on the applied cherry-picks:
  - ngc --noEmit: no errors (3 existing warnings).
  - UI full Karma: 3046 pass, 3 fail. All 3 are the known load-flaky tests: the two Form 8949 fit tests and the
    UnsavedChangesDialog focus test.
  - Backend full suite: STOPPED partway (157 report files, 790 tests, 0 fail / 0 err). It is NOT complete, so the guard set
    and FlagWordsGuardTest have not been confirmed.
- Next:
  1. Redo the cherry-pick.
  2. Run the full backend suite with reports cleared, including the guards and FlagWordsGuardTest.
  3. Restart the backend (V791). Docker Desktop was started; the backend dev server is NOT running. The UI dev server was
     restarted (ui-dev-12.log).
  4. Run the e2e specs. None has been run yet: review2-rve-fixes, other-tax-items-screen, medicaid-waiver-screen-review,
     lump-sum-screen, open-questions-b64-k1-crp-schedule-se, form4797-installment-likekind, like-kind-exchanges-form-8824,
     like-kind-exchanges-screen, like-kind-exchanges-screen-review-2026-12, rental-income-screen,
     rental-screen-review-2026-12-15, rental-annual-totals-split, se-tax-options-screen, se-tax-options-save-load,
     nol-carryforward-bridge, general-business-credit-screen, form3800-carryforward-by-credit-and-year.
  5. Write the docs with the drafted script scratchpad/docs_rve.py (args: scratchpad dir, UTC time, be sha, ui sha). It makes
     N-81 (Q1, Q3, Q4 "built closest to the IRS text - morning review"; Q2 accepted) and marks N-73 Q5, N-75 A14,
     N-76 x2, N-80 (1)/(4) BUILT.
  6. Then merge screen-rvd after its "FINAL DONE" line.
