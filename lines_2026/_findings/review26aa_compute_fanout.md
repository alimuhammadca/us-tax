# review26aa - compute_fanout (nested whole-return computes per request)

Read-only review of origin/main 4eecb286. No code changed. Evidence: dev log
`C:/Users/alimu/AppData/Local/Temp/claude/9ad50816dc0c7184/5c0ffef6-bfb2-4d3e-9785-5bf752aa5428/scratchpad/dev.log`, grouped by
`mdc.requestId`, counting `Tax return compute start` (logged once per `prepareReturn` = one whole-return pass, re-runs included).
Helper scripts: `.../scratchpad/cf_log.py`, `cf_tree.py`, `cf_seq.py` (same folder).

## Measured (after the 4eecb286 restart at 09:04:44; MFS pair + 3 dependent_own returns, no re-runs fired)

| request | passes | time | breakdown (from the line-15 AGI each pass logs: head 80,000 / spouse 50,000 / kids 5,000, 3,500, 2,000) |
|---|---|---|---|
| POST /compute/27 (mfs_head) | 30 | 21.3 s | head-res 1 + gross-income test 27 + spouse-res 1 + final head 1 |
| POST /compute/28 (mfs_spouse) | 30 | 20 s | same shape |
| POST /compute/29,30,31 (dependent_own) | 38 each | 25 s | 30 (the parent head compute runs the 63(c)(6) resolution, which runs the test) + spouse 1 + 2 siblings x (1 + 2 parents) + own 1 |
| POST /compute (primary) | ~30 (not in this log; derived) | | 1 + test 27 with the resolution nested inside (2) |

One "Compute return" click (`computeAllCollectingBlocks`, us-tax-ui `service/tax-return.service.ts:233-257`) sends 1 + 2 + N
sequential requests, so this household runs about **204 whole-return passes per click** (~0.68 s each, ~2.3 min). Before 4eecb286 the
same requests ran 57 / 30 / 128 (first session in the log).

## Call tree of nested computes

`prepare(long)` (`TaxReturnComputeService.java:390`) -> `ScopedForms.enter` (clean ComputeState pass frame; control state crosses)
-> `prepareReturnRow` (:403). Kinds:

- **primary** (:416) -> `prepare(uid)`.
- **mfs_head / mfs_spouse** (:430-449) -> `applyHouseholdDeductionElection` (:462) -> `resolveSection63c6Election` (:489, memo
  `ComputeRequestCache.section63c6ElectionByUid`, key uid only) -> `computeSection63c6Election` (:510) sets the control flag
  `RESOLVING_DEDUCTION_ELECTION` and runs **`prepare(head)` + `prepare(spouse)`** (:523-524) -> then this leg's `prepare(uid)`.
- **dependent_own** (:419-428) -> `scopeForDependentOwn` (:577) -> `KiddieTaxParentReader.getParentReturnInfo` (:624 ->
  `KiddieTaxParentReader.java:99`) = **`prepare(legId)` for each of P parent returns** (P = 2 with a mfs pair, else 1 primary)
  (`:143`) -> `getSiblingKiddieInfo` (:635 -> `:238`) = **`prepare(siblingId)` for each of the N-1 other dependent_own returns**
  (`:257`, guard `IN_SIBLING_READ` so the sibling skips its own sibling read but still does its P parent reads) -> `prepare(uid)`.
- every pass: `prepare(String)` (:2283) -> `preparePass` -> `CommunityProperty.prefetchOtherSpouse` (:2324 ->
  `CommunityProperty.java:364`) = **one more whole-return compute of the other spouse's view** when MFS + (community property state
  with a business of the other spouse, or joint estimated payments with no agreed share); skipped under the control flag `PUBLISH`.
- every pass of a return with dependents: `applyQualifyingRelativeGrossIncomeTest` (:991, call :3768) -> under the control flag
  `IN_DEPENDENT_GROSS_INCOME_DERIVATION`, cached per request (4eecb286, key uid|year) ->
  `KiddieTaxParentReader.dependentOwnGrossIncomeBySsn` (:320) = **`prepare(depId)` for every dependent_own return** (:332), each of
  which runs its full parent + sibling reads above.
- same-return re-runs `return prepare(uid)` inside `prepareReturn`: :4588, :4596 (RentalSaleGain), :4863 (K1PassiveSeDeduction),
  :5124 (K1Section179.rerunForSe), :7420, :7435, :7876 (QtpCreditExpensesPass), :8164, :8623, :8649, :8686, :8710-8752
  (Form4952ActivityInterest, Form8990TwoPass x2, Form8990ScheduleC, Form6781CarrybackLimit x2, CreditBasisReduction, Form4684SectionB,
  Form8829Line11Worksheet, HomeOfficeCasualty), :8768 + :8783 (standard AND itemized branch), :8849, :8960, :8978, :8991 / :9016,
  :9221. These run in the SAME frame (`ComputeState.enter(false)`); their result is a function of the pass-state overrides they set -
  **never memoizable**. Each is a full pass and repeats the community-property prefetch (cf-5).
- request level: `TaxReturnResource.compute` (:169), `computeForReturn` (:246), `getFlags` (:117 + spouse leg :123 + each
  dependent :145, one request), `OptimizerService.compareJointVsSeparate` (:96-98 primary + both legs, one request).

### Growth (current), per request

N = dependent_own returns, P = parent returns (2 with a separate-return pair, 1 joint), R = 2 when the pair's election is AUTO.

- gross-income test, once per request: G = N x [1 + P + (N-1)(1+P)] = **N^2 (1+P)** (N=3, P=2: 27 - matches the log).
- leg request = G + R + 1; dependent request = G + R + 1 + (P-1) + (N-1)(1+P) + 1; primary = 1 + G + R.
- one click = primary + P legs + N dependent requests = **O(N^3)**: N=3 -> ~204 passes (2.3 min); N=5 -> ~690 (~8 min);
  N=10 -> ~4,200 (~48 min). Every pass is further multiplied by (1 + re-runs it triggers) and, in a community-property MFS
  household, by 2 (prefetch). `TaxReturnResource` has no limiter (PerUserRateLimiter is used only by SupportResource /
  TaxScenariosResource), and nothing caps the number of dependent_own returns - relevant to **Q-R26x-sec-2**: today the cost of one
  click is cubic in the dependents filing their own return, so a per-account "one compute at a time" lock is not enough on its own;
  cf-1..cf-3 bring it to linear per request.

## Findings (ordered by saving)

### R26aa-cf-1 - FIXED d752b631 - the gross-income test computes each dependent's return with full Form 8615 parent and sibling reads it never uses
- call site: `KiddieTaxParentReader.java:332` (`prepare(tr.taxReturnId)` inside `dependentOwnGrossIncomeBySsn`) ->
  `TaxReturnComputeService.java:624` / `:635` (parent + sibling reads in `scopeForDependentOwn`).
- repeats per request: N^2 (1+P) passes where N are needed (27 vs 3 here). Each parent leg is computed 9 times, each sibling-mode
  dependent twice, all with identical inputs (same return id, `RESOLVING`=true, `IN_DEPENDENT_GROSS_INCOME_DERIVATION`=true).
- why it is safe: the test reads only `DependentGrossIncome.of` (Form 1040 line 9, line 7a loss, Schedule C line 7, Schedule F line 9,
  Schedule E rents / royalties, Form 4835 line 7, Schedule 1 lines 4 / 8a). The parent / sibling reads only build the synthetic
  `kiddie-income-taxpayer` form (Form 8615 lines 6-10 = tax, never income); with parent income 0 the scoper leaves it out
  (`DependentOwnFormScoper.java:229`). Nothing in line 9 or the gross amounts reads Form 8615.
- fix: a control-state flag (`ComputeState.control`, restore-not-reset) `GROSS_INCOME_ONLY` set around the `prepare` at :332;
  `scopeForDependentOwn` skips the two reader calls when it is set. The flag-built computation must not leave the loader (only the
  BigDecimal map is cached - already so).
- saving: G N^2(1+P) -> N. Leg request 30 -> 6; dependent request 38 -> 14; primary ~30 -> 4 (no parent reads inside the test, so
  the 63(c)(6) resolution is no longer triggered there). Click 204 -> ~58.
- side benefit: no parent leg is ever computed inside the derivation any more, which removes hazards cf-6 (b) and cf-7.
- test: household with a mfs pair + 3 dependent_own (a 20-year-old non-student with 6,000 of interest -> DEPENDENT_FAILS_GROSS_INCOME_TEST
  still raised, same 6,000); a pass counter (test hook on `ComputeState.enter`) shows 6 passes for `prepare(headId)`.
- risk: low. Verify `computeForm8615` / Form 1062 do not feed any income line (they feed line 16 only).

### R26aa-cf-2 - FIXED 1d017fec - the test computes every dependent_own return even when no dependent is subject to it
- call site: `TaxReturnComputeService.java:1006-1007` (loader called before the loop at :1023 that decides who is tested).
- repeats per request: N passes (after cf-1) for dependents that are qualifying children (under 19, student under 24, disabled -
  `isSubjectToGrossIncomeTest` :1059) or have a typed gross income - their result is discarded. Here 4 of 5 dependents are CTC
  children, so most of the 3 are wasted.
- fix: build the SSN set {dependents with `isSubjectToGrossIncomeTest` && `grossIncome() == null`} first; skip the loader when empty;
  pass the set to `dependentOwnGrossIncomeBySsn` and cache per dependent return (key uid|year|taxReturnId) instead of the whole map
  (two MFS legs claim different dependents, so a per-set key would miss).
- saving: G -> q (0..N, usually 0). Leg request 6 -> 3..6; dependent request 14 -> 11..14 (before cf-3); primary 4 -> 1..4.
- test: same household, all three own-return dependents aged 10-16 -> `dependentOwnGrossIncomeBySsn` never called (spy), leg = 3 passes.
- risk: low; age / student / disabled come from the parent's own dependent list, the same in every pass of that return.

### R26aa-cf-3 - FIXED 973cc75c (sibling read left out of the key: no effect on a parent) - each dependent request computes the parent returns again for every sibling
- call site: `KiddieTaxParentReader.java:143` (`computeInfo`), reached from `TaxReturnComputeService.java:624` for the dependent and
  again for each sibling inside `getSiblingKiddieInfo` (:257 -> that sibling's `scopeForDependentOwn`).
- repeats per request: P x N (2 x 3 = 6 parent passes; 2 distinct).
- safe key (memo `ParentReturnInfo`, an immutable record, in `ComputeRequestCache`): uid | tax year (`currentContext.taxYear()`) |
  `RESOLVING_DEDUCTION_ELECTION` | `IN_DEPENDENT_GROSS_INCOME_DERIVATION` | `GROSS_INCOME_ONLY` (cf-1). Store and hit **only when
  `CommunityProperty.PUBLISH` is null** (a compute under PUBLISH skips its own prefetch and does not split - wrong for a parent read).
  `IN_SIBLING_READ` does not change a parent leg's result (legs have no sibling read; the test is cached / income-only) but costs
  nothing to include. Memo at this level (not at `prepare(long)`) because it captures the out-channel `Form8615Feitw.PARENT`
  (read by `withParentFeitw` right after the compute) inside the value - a `prepare(long)` memo would have to replay
  `Form8615Feitw.PARENT/LAST` and `Form8615SiblingSlices.LAST`.
- saving: dependent request 14 -> 10 (with cf-1), 7..10 with cf-2. Click (with cf-1+2+3): primary 1..4 + legs 2 x 3..6 + deps
  3 x 7..10 = **28..46** (from ~204).
- test: dependent request with 3 own-return dependents -> `prepare(headId)` entered exactly once with RESOLVING=false.
- risk: low-medium. The DB must not change mid-request: `OptimizerService` calls `enableMfs` / `disableMfs` (rows change) - computes
  run only between them, but clear the memo on any lifecycle write to be safe. `syncLegFilingStatus` (:445) writes on each leg
  compute; a hit skips an idempotent write only.

### R26aa-cf-4 - FIXED be d9a04b19 / ui a1f30ce (2026-12-10) - one click recomputes the same parents, resolution and siblings in 1 + 2 + N separate requests
- call site: us-tax-ui `service/tax-return.service.ts:233-257` (`computeAllCollectingBlocks`) and `:196-224`
  (`computeAllAndOptimize`) - sequential `POST /compute` then `POST /compute/{id}` per return; each request starts with an empty
  `@RequestScoped` cache.
- repeats per click: the 63(c)(6) resolution (2 passes) runs in every leg and dependent request (5x here), each parent leg in every
  dependent request, each sibling-mode dependent in N-1 requests.
- fix: one backend request for the whole household (e.g. `POST /tax-return/compute-all` returning {primary, per-return results,
  per-return blocks}) so the request cache spans the click; keep the per-return endpoints for single tabs. Saving rule unchanged
  (save primary to out_*, the others under their id). Alternative (riskier): a cache across requests keyed on a household inputs
  revision - needs a bump on every save path (personal forms, statements, dependents, tax_return_v2, prior-year rows).
- saving: distinct passes per click = primary 1 + q + R 2 + P legs + N sibling-mode + N full = **5 + 2N + q** (11..14 here, O(N)).
- risk: medium (API + UI change; a 409 on one return must not hide the others - return blocks per return as the UI collects today).
  `decision needed: no` (no input field, statement or form layout change).

### R26aa-cf-5 - FIXED c3e52918 - the community-property / joint-estimated-payment prefetch recomputes the other spouse on every pass, re-runs included
- call site: `TaxReturnComputeService.java:2324` -> `CommunityProperty.java:364-405` (`svc.prepare(uid)` at :396).
- repeats per request: one extra whole-return compute per pass of an MFS return that qualifies (community property state + other
  spouse has a business, or joint estimated payments with no agreed share). A leg request runs it for head-res, spouse-res and the
  final leg, and again for every same-return re-run (each of the ~25 re-run sites above re-enters `preparePass`); the other view's
  own re-runs multiply it. Not in this log (household not in a community property state).
- safe key (memo {OTHER rows, OTHER_TAX}): uid | year | other view kind (`mfs_head`/`mfs_spouse`) | whether a scoped map is active |
  `RESOLVING_DEDUCTION_ELECTION` (the view's line-8778 itemized branch reads it) | `IN_DEPENDENT_GROSS_INCOME_DERIVATION` |
  `IN_SIBLING_READ`. The view runs in a clean pass frame (`ComputeState.enter(true)`), so the caller's re-run overrides do not reach
  it - which is exactly why the same-return re-runs can reuse it.
- saving: (1 + re-runs) other-view computes per leg pass -> 1 per key per request; with 3 re-runs on each leg ~8 -> 2 per leg request.
- also: the prefetch loads the household's whole personal-forms map (`getPersonalForms`, :367) on every pass of every return before
  deciding it does not apply (DB load, not a compute) - check `applies`/`prorate` from the already-loaded forms first.
- risk: low.

### R26aa-cf-6 - nested computes whose result depends on the caller's ThreadLocal state (a memo keyed without it would be wrong)
(a) same-return re-runs (all `return prepare(uid)` sites listed above): pass-state overrides are their input - not memoizable.
(b) `IN_DEPENDENT_GROSS_INCOME_DERIVATION` (control, :989) crosses into every nested compute: a parent leg computed inside the test
    skips the test itself, so a qualifying relative over $5,300 is still counted there (ODC, and a head-of-household leg whose
    qualifying person is that relative). Today only Form 8615 inputs of the test's dependent computes see it (no effect on gross
    income) - but see cf-7.
(c) `RESOLVING_DEDUCTION_ELECTION` (control, :247): legs computed under it keep raw AUTO (:465) and skip the B24 itemized branch
    (:8778) - different from the final leg.
(d) `KiddieTaxParentReader.IN_SIBLING_READ` (control, :229): a dependent computed as a sibling has no line 7 pooling.
(e) `CommunityProperty.PUBLISH` (control, :304): any compute nested under the other-spouse view (its gross-income test's dependents
    and their parent legs) skips its own prefetch, publishes instead of splitting, and writes into the view's `published[]` (the
    view's own later split at :4875 / `publishTotalTax` overwrites it, so the final values are right today). A memo must neither
    store nor hit under PUBLISH; better, `ScopedForms.enter` should clear PUBLISH (and restore it) for a different return.
Out-channels a `prepare(long)`-level memo would have to replay: `Form8615Feitw.PARENT/LAST`, `Form8615SiblingSlices.LAST`,
`CommunityProperty.PUBLISH` slots; side effects: `currentContext.setTaxYear` (:412, never restored), `syncLegFilingStatus` (:445).
Returned `TaxReturnComputation` objects are mutated by callers (`flags().add`, `setDeductionElection` at :8790-8800), so a memo
must hold small immutable records, not shared computations. Hence the reader-level memos in cf-1..3/5.

### R26aa-cf-7 - FIXED 8e1bfc28 (not cached inside the derivation) - existing memo hazard: the 63(c)(6) election cache is keyed on uid only and can be filled inside the gross-income test
- call site: `TaxReturnComputeService.java:489-507` (`resolveSection63c6Election`), first filled in a primary or optimizer request
  from `getParentReturnInfo` inside the test (`prepare(primary)` at `OptimizerService.java:96` -> test -> dependent -> parent leg ->
  resolution) with `IN_DEPENDENT_GROSS_INCOME_DERIVATION`=true, so both resolver legs skip the gross-income test (cf-6 b);
  `OptimizerService.java:97-98` then compute the real legs with that cached election.
- effect: a leg whose head-of-household status rests on a qualifying relative who fails the $5,300 test resolves as head of household
  (AUTO, own choice) instead of married filing separately (one method for both, line 12b) - the optimizer's MFS total can use the
  wrong standard / itemized method. Narrow (optimizer + MFS-or-HOH split + failing relative + itemizing close to standard).
- fix: cf-1 removes the path (no parent computes inside the test). Independently: key `uid|year|IN_DEPENDENT_GROSS_INCOME_DERIVATION`
  or do not cache a resolution made while that flag is set.
- test: optimizer, legs where the head's only HoH qualifying person is a parent with 6,000 gross income from her own return ->
  the head leg is MFS and the cached election equals the one resolved in a plain `prepare(headId)` request.
- risk: low. `decision needed: no`.

### R26aa-cf-8 (correctness, found on the way) - FIXED 7fb6e672 - the prefetched other-spouse view skips the 63(c)(6) stamp, so the joint estimated
payment split can use the other spouse's tax under the wrong deduction method
- call site: `CommunityProperty.java:386-396` builds `otherView = MfsFormScoper.scope(all, kind)` and computes it; unlike
  `prepareReturnRow` (:438-439) it does not run `applyHouseholdDeductionElection` or `MfsLine12b.stamp`. `OTHER_TAX` (line 24 of
  that view, `publishTotalTax`) prorates joint estimated payments with no agreed share (B120, Pub. 505).
- effect: when 63(c)(6) forces both returns to itemize (or both standard) against the other spouse's own AUTO choice, the other
  spouse's tax used for the split differs from their real separate return, so each return's share of the joint payments (Form 1040
  line 26) is off. Business rows (Schedule C/F net, SE tax, QBI) are not affected by the method.
- fix: when the persistent pair exists, prefetch via the other leg's row (`prepare(otherLegId)` path, which stamps), or call the same
  two stamps on `otherView`. Severity: wrong tax amount (line 26 split), narrow. `decision needed: no`.
- test: MFS pair, joint estimated payments 10,000 with no share; head itemized 30,000 vs standard 16,100, spouse itemized 2,000 ->
  ITEMIZED|ITEMIZED; the spouse's view line 24 used for the split must be the one with 2,000 itemized, not 16,100 standard.

## Summary

| step | leg request | dependent request | primary | one click (N=3, P=2) | growth per click |
|---|---|---|---|---|---|
| now (4eecb286) | 30 | 38 | ~30 | ~204 | O(N^3) |
| + cf-1 | 6 | 14 | 4 | ~58 | O(N^2) |
| + cf-2 | 3..6 | 11..14 | 1..4 | ~40..58 | O(N^2) |
| + cf-3 | 3..6 | 7..10 | 1..4 | 28..46 | O(N^2) (N requests x N-1 siblings) |
| + cf-4 (one request per click) | - | - | - | 11..14 (5 + 2N + q) | O(N) |
| cf-5 | removes (re-runs x 1) other-spouse computes per leg pass in a community-property / joint-payment MFS household | | | | |

No owner decision needed for any item. Q-R26x-sec-2 note: with cf-1..cf-3 a request is O(N); a dependent-count cap is still worth
having for the click (O(N^2) without cf-4).


## Status (2026-12-09)
be 1eca7b87 (harness) .. a1150cc1 pushed. Passes per request (separate returns + 3 dependent returns): 30/30/30/38/38/38 -> 2/4/4/8/8/8, optimizer 32 -> 6. Equivalence: 706 computed returns identical; only cf-8 changes (the itemizing household spouse return, 2 snapshots). cf-4 FIXED (be d9a04b19, ui a1f30ce): POST /api/tax-return/compute-all, one request per click; ComputeAllEquivalenceTest - every saved and refused return identical to the former request-by-request sequence; passes per click 34 -> 17 (separate returns + 3 dependent returns), 13 -> 11 (joint + 3 kiddie-tax returns), Compute anyway 16 -> 11; harness 59 classes / 738 returns, 0 failing.
