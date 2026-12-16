# rvd merge notes (builder rvd, 2026-12-15) - STOPPED AT A SAFE POINT (owner out of credits)

Worktrees: C:/us-tax/us-tax-be-rvd and C:/us-tax/us-tax-ui-rvd, branch screen-rvd. No migration used (V790 still free). No notes files edited.
Everything is committed; the last backend commit is a WIP commit (item 7 half done - the backend suite is NOT green on it, see below).

## Status per item

1. N-62 (f) line 24f per Form W-2 with code H - DONE (backend commit "wip: rvd N-62 (f) ...").
   Line24fCodeH.figure: each Form W-2's code H limited to 25% of THAT form's box 1 (26 U.S.C. 219(b)(3)(B) -> 415(c)(3)(A)), then
   the person's total capped at $7,000; code comment quotes the statute and Pub. 525 (box 1 not reduced, nothing added back).
   Flag text of SCHEDULE1_LINE24F_CODE_H_OVER_LIMIT_* now says "25% of the pay in box 1 of the Form W-2 that shows the code H (the
   pay from the employer that maintains the plan, Pub. 525)" (advisory, overridable as before). UI help already said "that job's pay".
   Re-pinned IncomeAdjustmentsScreenReviewTest.line24fIsFilledFromCodeHWithThePub525Limit: (d) 10,000/4,000 + 40,000/3,000 -> 2,500 +
   3,000 = 5,500 (rva: 7,000); (e) owner pin W-2 A 10,000 code H 4,000 + W-2 B 90,000 -> 2,500 (rva: 4,000); (f) 2,500 + 5,000 ->
   7,000 cap. 21/21 pass. No e2e changed (rva changed none for 24f).

2. N-72 (4) business / farm cancelled debt per person for insolvency - DONE (commit "wip: rvd N-72 (4) ...").
   CancelledDebtBusinessFarm: new in-memory key BF_OWN ("codBusinessFarmOwn") = the person's own picked business/farm debt (the
   businesses/farms on their own copy) put on both people's other-incomes copies on a joint return; OtherIncomeFixes.insolvency caps a
   person at own 8c + own BF debt (was: the household BF total on the Family Head's copy). The pre-pass allocates each spouse's
   insolvency exclusion only over that spouse's own pools. withBusinessFarmCod now takes the seeded array (one-line call site).
   Tests OtherIncomeScreenReviewTest (+3, fail before the fix): you insolvent 6,000 / spouse's business debt 10,000 -> nothing
   excluded, line 3 30,000 (was 24,000); control spouse insolvent -> 6,000 off, line 3 24,000; you 2,000 own 8c -> 2,000 off your 8c
   only, line 3 30,000 (was 25,000). 17/17 pass; OwnerAnswersD26Batch3/5 pass.

3. N-72 Other pay listed only for its own answers - DONE (UI commit "wip: rvd N-72 Other pay listed only for its own answers").
   utils/plan-wage-answers.ts: OTHER_PAY_SCREENS + otherPayHoldsOwnAnswers (ignores disabilityPensions / correctiveDistributions);
   used by screenHoldsSavedAnswers (msa-ltc-parts.ts) and the dependent path in shell.component.ts. Karma plan-wage-answers.spec 6/6.

4. N-72 PSO exclusion per plan - DONE (commit "wip: rvd N-72 PSO exclusion per plan").
   New PsoPerPlan: line 1h worked plan by plan (each card's premiums capped at that plan's own 1h amount, one $3,000 a person);
   line 5b: a plan's premiums less its own 1h use, capped at its own taxable amount and the $3,000 left (was min(5b premiums, 3,000)
   - 1h use). Wired in Line1WageComputations, OtherPayForms (BY_ID map), PensionCards, CommunityProperty (save/restore).
   PensionScreenCardsTest +4: another pension's 5b untouched (20,000); two disability pensions on 1h -> 20,000 (was 18,000); own
   premiums 2,500 on the 5b plan -> 18,000 (RE-PIN of behaviour: was 18,500, i.e. 2,500 total below "smaller of premiums or
   $3,000"); a plan partly on 1h (2,000) with 3,000 premiums -> 1h 0, 5b 9,000. 24/24 pass.

5. Schedule 1 line 24b beside 8l (UI, utils/jury-pay-given.ts pattern) - NOT STARTED.
6. Dependent's plan RMD waiver reason (new saved field, V790) - NOT STARTED.
8. Q-rva-5 split IRA "put into a workplace plan" answer (new saved answer) - NOT STARTED.

7. Remove the old person-wide pension path - HALF DONE (last backend commit, marked WIP).
   Done: TaxReturnComputeService.computePensionForPerson always uses the cards (538 lines removed) + the dead helpers
   computePensionTaxableViaSimplifiedMethod / ViaPerStream / ViaGeneralRule / sumStreamGrossAmounts; PensionCards.on(form) = form != null;
   OtherPayForms V660 pick branch removed; PsoPlanDistribution.java deleted; PlanRmd person-wide work-out removed (byPlan only);
   LowIrsFixesChunk1.flagPensionTaxableBlank (advisory PENSION_TAXABLE_AMOUNT_BLANK_*) removed with its call - the card's
   PENSION_TAXABLE_AMOUNT_NEEDS_COST_* stop covers it; UI flag-form-links rows for PENSION_TAXABLE_AMOUNT_BLANK_* removed (UI change NOT
   yet committed separately - included in the UI WIP commit).
   Fixes found while converting (card path defects, now fixed): Simplified Method line 10 output from the single statement worksheet
   (PriorYearCarryC.noteSimplifiedLine10 / LowIrsFixesChunk1.simplifiedMethodLine10(form, owner)); exception 19 statement advisory also
   when 19 sits beside another number (PensionCards.USES_19); exception 05 with a blank amount on a card no longer excludes the whole
   distribution (left to Form5329MedicalEducation, TYPED_05 marker when typed); exception 08 not allowed on a plan (IRA only).
   Tests converted to statementAnswers so far (all pass): OwnerAnswersQ78To82Test (3), OtherPayScreenSplitTest (2), LowIrsFixesChunk1Test
   (2), Batch113_91_79_132_107Test.thePlanRmdIsTheBalanceOverTheTableIIIDivisor, FirstRmdCarryTest.anEmployerPlanAddsItToo,
   EarlyDistributionBaseAndIraPriorExcessTest (4; RE-PIN theTaxFreePartIsShared...: 10% tax 1,200, was 1,100 - the worksheet belongs to
   one statement, "figure the taxable part of each separately"), Form4972ChoicesTest (fixture keys), Form4972ScreenBuildTest.r3,
   Form5329AuditFixesTest (2), Form5329MedicalEducationTest.onAJointReturnTheSpousesOwnFormAndLine4Drop (passes).
   STILL FAILING after conversion: Form5329MedicalEducationTest.exception08IsForIrasOnlyAndAStudentWhoIsNotAChildDoesNotCount -
   form5329() is null (the code 1 401(k) card with only exception 08 produces no Form 5329; check whether the card fixture's
   statement id "p401k" matches / why the 10% isn't raised - expected 2,000). PensionScreenCardsTest passes after the 05/08 change.
   REMAINING failing tests to convert (from the full-suite run on this branch):
   - Line5b2026RebuildTest.aSurvivorKeepsTheRetireesAge, .box9bCostAddsBackThePriorRecovery
   - OwnerAnswerFb3EarlyExceptionTest.exceptionAppliesYesWithCode01, .exceptionNumberAloneIsAnAnswer
   - Review26kScenarioGTest.g6PensionSimplifiedMethod; Review26lRobustnessTest.fuzzAllScenarios; Review26mScenarioLTest.l5, .l7;
     Review26nScenarioNTest.n5; Review26pScenarioRTest.r1; Review26uScenarioWTest.w3a, .w6; Review26wDfFixesTest.df9 (2)
   - TaxReturnComputeServiceTest (19): computesPensionDistributionsWithLine5cAndOutputForms, computesPensionEarlyDistributionCodeSTriggersForm5329,
     computesPensionGeneralRule, computesPensionPsoExclusionCappedAt3000, computesPensionSimplifiedMethodBasic / FullyRecoveredBasis /
     WithPriorYearRecovery, earlyDistributionCodeOneAppliesTenPercentRate, perAnnuityStream* (3), pensionLine5bZeroWhenFullRollover...,
     and 7 validation tests of old person-wide fields (flagsGeneralRuleExclusionRatioOutOfRange x2, flagsMultiAnnuityBasisRecovery...,
     flagsPsoElectedWithoutPensionIncome..., flagsRolloverFlagWithoutAmount..., flagsSimplifiedMethodInputsMissing...,
     flagsWhenBothSimplifiedMethodAndGeneralRuleSelected...) - those flags were raised only by the removed path; recommend deleting
     those 7 tests and checking NonOverrideableFlags / flag-form-links / BlockingFlagMessagesTest for the dead codes.
   - Still dead but kept: LowIrsFixesChunk1.simplifiedMethodLine10(Map)/seedPriorRecovery (old keys), Wave2FieldsW1.withoutPsoOtherPlan.
   If the merge cannot wait for the rest: revert the last backend WIP commit (items 1-4 are in earlier commits and independent).

## Not run yet
Guards (BlockingFlagMessagesTest etc., FlagWordsGuardTest), the full suite on the final state, the UI all-components / yes-no-guard
specs, ngc type-check of the UI change. Constant pool test passed after item 7's removal (pool shrank).

## e2e to run after merge
income-adjustments-v768.spec.ts (24f unchanged 3,000 case), any pension / other-pay / cancelled-debt specs; none written or changed.

## Notes text (for when the items are finished)
history.md: "2026-12-16 rvd: line 24f limited per Form W-2 with code H (219(b)(3)(B)/415(c)(3)(A), reverses rva); joint insolvency
counts only the person's own business/farm cancelled debt (CancelledDebtBusinessFarm BF_OWN); Other pay listed only for its own
answers; public safety officer premiums reduce only their own plan (PsoPerPlan); old person-wide pension path being removed (WIP)."
outstanding.md: mark N-62 (f) CORRECTED/BUILT (rvd), N-72 (4) BUILT, N-72 leftovers (Other pay listing, PSO plan) BUILT; N-74 leftover
(old path) IN PROGRESS; items 5, 6, 8 still TO BUILD.

## Open questions
- Exception 08 answered on a plan's card is now ignored silently (IRA only per the Form 5329 text); a notice could be added.
- Simplified Method line 10 is output only when exactly one statement worksheet uses the Simplified Method (two or more: none).

## PAUSED (2026-12-16, owner pause) - both branches committed and pushed (backend 3e30c7913, UI fdfa2a2f)
- Items 1-4: DONE (unchanged from above).
- Item 3 of the resume brief (exception 08 notice): DONE in 3e30c7913 - PensionCards.allowed adds advisory
  FORM_5329_EXCEPTION_08_IRA_ONLY_<role> (quotes Form 5329 line 2, "the 10% additional tax stays on this plan's distribution").
  Not yet added: a flag-form-links.ts row for it (UI), BlockingFlagMessages / FlagWordsGuard not run.
- Item 7: STILL HALF DONE. Since the last notes: Form5329MedicalEducationTest.exception08... converted (reads EarlyTaxProbe - no Form 5329
  when nothing is excepted on code 1; also asserts the new 08 notice); OwnerAnswerFb3EarlyExceptionTest 2 tests converted to card
  exceptions (01 + separationYear 2026). These three were edited but NOT re-run.
  Remaining failing (unchanged): Line5b2026RebuildTest (2), Review26k g6, Review26l fuzz, Review26m l5/l7, Review26n n5, Review26p r1,
  Review26u w3a/w6, Review26w df9 (2), TaxReturnComputeServiceTest 19 (12 to convert, 7 to delete).
  Found: ALL person-wide pension validators/preprocessors are dead (their keys are in PensionCards.GONE, stripped in seed):
  emitAnnuityMethodMutualExclusionFlag, emitSimplifiedMethodInputsMissingFlag (person-wide only; the stream path PensionStreamInputs
  still raises PENSION_SIMPLIFIED_METHOD_INPUTS_MISSING_* - KEEP that code), emitGeneralRuleRatioOutOfRangeFlag,
  emitMultiAnnuityBasisRecoveryFlag, emitPsoElectedWithoutPensionIncomeFlag, emitRolloverFlagWithoutAmountFlag (derive sets flag+amount
  together), withSimplifiedMethodRrbCostAndAge (+ PensionSurvivorAge.annuitantAge), PensionCostFromStatements.withBox9bCost/withPaymentCount,
  SimplifiedMethodRequired person-wide branch, emitRrbTaxFreePartNotFiguredFlag (empty body). Plan: delete them + calls
  (TaxReturnComputeService ~18810-18990, 19470-19900), delete the 7 flag tests, remove codes PENSION_ANNUITY_METHOD_BOTH_SELECTED_*,
  PENSION_GENERAL_RULE_EXCLUSION_RATIO_OUT_OF_RANGE_*, PENSION_BASIS_RECOVERY_PER_ANNUITY_LIMITATION_*, PENSION_PSO_ELECTED_WITHOUT_PENSION_INCOME_*,
  PENSION_ROLLOVER_FLAG_WITHOUT_AMOUNT_* from NonOverrideableFlags (lines ~268-307) and flag-form-links.ts (~1314-1335); adjust
  Deferred1FBatch9Test / Stage1StatementFillTest (they call the dead helpers directly).
  Line5b2026RebuildTest plan: convert to annuityStreams + form1099RId (a typed stream age is kept, so the survivor case gives 16,800 and
  a blank age 49 -> 17,300); the person-wide SURVIVOR_AGE_KEPT / AGE_FROM_STARTING_DATE flag assertions go with the dead path.
- Items 5, 6, 8: NOT STARTED (V790 still free).
- Not run: guards, FlagWordsGuardTest, full suite, ngc, Karma.
