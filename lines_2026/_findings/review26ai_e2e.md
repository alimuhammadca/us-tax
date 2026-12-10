# review26ai - e2e repair after the compute-all job change (Q-R26ah-sec-6)

Run on 2026-12-10 against be 2d8e34c4 (+ f0b1dddf Form 4547 follow-up) and ui 27c5632, backend fully restarted (V740 ran,
started clean, no ComputeJobsProducer / advisory-lock errors at startup).

## R26ai-e2e-1 (APP BUG, open, BLOCKER): every "Compute return" job fails at once - UnauthorizedException on the job thread

- **Symptom:** POST `/api/tax-return/compute-all` answers 202 {jobId}; 3 ms later dev log shows
  `WARN com.ustax.microservices.ComputeJobs "compute job failed actor=..."` with `io.quarkus.security.UnauthorizedException`
  (frames: `AuthenticatedCheck.doApply` <- `TaxReturnResource_Subclass.computeAllFor` <- `TaxReturnResource.lambda$computeAll$2`
  (line 204) <- `ComputeJobs.runJob` (line 155)). GET `/compute-all/{jobId}` then answers 200 `{status: "failed", httpStatus: 500}`,
  so the UI never gets a computed return. Every spec that clicks Compute return (or reads the done job) times out waiting for the
  GET whose job is done (e.g. `line9-total-income.spec.ts:41`, 90 s).
- **Cause:** `C:/us-tax/us-tax-be/src/main/java/com/ustax/microservices/TaxReturnResource.java:26` puts `@Authenticated` on the
  whole class. The job's lambda (line 204) calls `computeAllFor` (line 265, package-private) on `this`, which is the ArC
  intercepted subclass, so the security interceptor runs again - but on the job thread. The executor in
  `C:/us-tax/us-tax-be/src/main/java/com/ustax/microservices/ComputeJobsProducer.java:49-54` propagates `ThreadContext.NONE`, and
  `ArcJobScope.begin` (line 75-87) only activates a fresh request context and stamps `CurrentContext` uid / tax year; it does not
  associate a SecurityIdentity. In that fresh request context the identity is anonymous -> `UnauthorizedException`. The same
  applies to the self-calls `computeHousehold` (276) and `computeOne` inside `computeAllFor`, which are package-private and
  intercepted too. Unit tests (`ComputeJobsTest` etc.) build the objects without CDI, so they cannot see it.
- **Repro:** any account; Compute return on any household (or POST `/api/tax-return/compute-all` `{}` with a valid token, then
  GET `/api/tax-return/compute-all/{jobId}`): status `failed`, error 500; dev log as above.
- **Likely fix (pick one):**
  1. Move the job body out of the `@Authenticated` resource: put `computeAllFor` / `computeHousehold` / `computeOne` in an
     `@ApplicationScoped` bean with no security annotation (the uid is already checked on the request thread in `computeAll`,
     line 197-199), and call that bean from the lambda; or
  2. In `ArcJobScope.begin`, after activating the request context, associate the caller's identity on the job thread
     (`Arc.container().instance(CurrentIdentityAssociation.class).get().setIdentity(identity)` with the SecurityIdentity captured
     on the request thread and passed through `ComputeJobs.start`) - this also keeps any `FirebaseIdentityUtil.requireUid(identity)`
     downstream working; or
  3. Mark the three job-side methods `@PermitAll` (method-level overrides the class `@Authenticated`) - smallest change, but
     leaves any other `@Authenticated` bean reached from the job (e.g. a call into `OptimizerResource` / `TaxReturnV2Resource`)
     still failing; check with a `@QuarkusIntegrationTest`-style e2e (one compute) after the fix.
- **Spec:** no change needed.

## R26ai-e2e-2 (APP BUG, open): "the other return could not be refigured" on every separate-return compute - NPE through the CDI proxy

- **Symptom:** dev log, 9 times during the probe run (hoh-split-filing, mfs-depreciation-home-office-and-optimizer-se,
  ptc-spouse-separate-dependents, optimizer specs - all of them still pass, because the failure is caught and logged):
  `WARN SeparateReturnRefigure "separate returns: the other return could not be refigured"` with
  `NullPointerException: Cannot invoke "PersonalDataService.getPersonalForms(String)" because "svc.personalDataService" is null`
  (frames `SeparateReturnRefigure.refigureOther:60` <- `TaxReturnResource.computeOne:390` <- `computeForReturn:355`).
- **Cause:** `TaxReturnResource.computeOne` (`C:/us-tax/us-tax-be/src/main/java/com/ustax/microservices/TaxReturnResource.java:390`)
  passes its injected `taxReturnComputeService` - an `@ApplicationScoped` bean, so the injected object is ArC's client proxy - to
  the static `SeparateReturnRefigure.refigureOther`, which reads the bean's FIELDS:
  `C:/us-tax/us-tax-be/src/main/java/com/ustax/microservices/SeparateReturnRefigure.java:60` (`svc.personalDataService`) and `:64`
  (`svc.currentContext`). Fields of a client proxy are never injected (only method calls are delegated), so they are null. Same
  pattern in `C:/us-tax/us-tax-be/src/main/java/com/ustax/microservices/OtherSeparateReturnTax.java:40-42` (`seed`:
  `svc.requestCache == null` -> silently returns, so the first return's tax is never seeded for the other). Added by e79ed66b /
  dc464ec0 (owner Q-R26ac-df-3, 2026-12-09); the unit tests construct the service directly, so they never see a proxy.
- **Effect:** owner Q-R26ac-df-3 does not work at all in the running app: when joint estimated tax payments are divided by tax
  (MFS / HOH split, no agreed share), computing one spouse's separate return never refigures and saves the other's, so the other
  return keeps a stale estimated-payment share (Form 1040 line 26) until it is computed itself.
- **Repro:** MFS household with Estimated tax payments "paid jointly" and no share; POST `/api/tax-return/compute/{spouse return id}`
  (or Compute return once R26ai-e2e-1 is fixed); dev log shows the NPE; the other return's line 26 is unchanged. (The NPE fires for
  every separate-return compute, before the `dividedByTax` check.)
- **Likely fix:** do not read fields off the proxy - give `TaxReturnComputeService` small accessor methods
  (`personalForms(uid)`, `taxYear()`, `requestCache()`) and call those, or pass `PersonalDataService` / `CurrentContext` /
  `ComputeRequestCache` from `TaxReturnResource`'s own injections. Add a test that goes through CDI (or at least asserts the
  "could not be refigured" warning is absent in an e2e MFS compute with joint estimates).

## Rerun after the fixes (be 6b141dba / 7fe66b30, ui 9efbbc3) - R26ai-e2e-1 and -2 verified fixed

Smoke: POST /compute-all 202 -> GET /compute-all/{jobId} done with the result; separate-return computes (POST /compute/{id})
logged no "the other return could not be refigured". Compute-job batch 353 passed + 2 flaky; tax batch 123 passed; rerun list
51 passed. The 2 flaky were R26ai-e2e-3 below (spec fixed).

## R26ai-e2e-3 (APP WEAKNESS, low; the spec was fixed): a saved screen reads "Leave without saving?" when the owner names arrive after the save

- **Seen in:** `C:/us-tax/us-tax-be/e2e/tests/line1h-other-earned-income.spec.ts` "Corrective distributions (current year)" and
  "Code 8 corrective with blank box 2a" - 7 of 10 repeats failed: after the owner pick + Save (status "Saved"), Compute return
  got "Leave without saving?" and the test timed out waiting for the compute-all GET.
- **Mechanism (probed in the page through `ng.getComponent(app-topbar).unsaved`):** the values taken right after the save read
  `label=you` for the "Whose Form 1099-R is this?" picker; ~0.5 s later the picker reads `label=E2E` and `isDirty()` is true. The
  options are `{ label: ownerNames.taxpayerLabel() }`
  (`C:/us-tax/us-tax-ui/src/app/forms/form-other-earned-income.component.ts:300-303`); `taxpayerLabel` falls back to "you" until
  the names load (`C:/us-tax/us-tax-ui/src/app/service/owner-names.service.ts:49`), and the service reloads the names after ANY
  personal save (the `personalData.updated` effect, lines 30-42). The unsaved-changes snapshot reads a PrimeNG select by its shown
  label (`unsaved-changes.service.ts`, `VALUE_NODES` `.p-select-label`), so a relabel with no change of value counts as an edit.
- **Why the spec hit it:** `seedRequiredDob` writes the first name by API, outside the app, so the app's name cache said "you"
  until the screen's own Save refreshed it. Spec fix: `openOtherEarnedIncomeForm` reloads the app after seeding (commit below).
- **Real-user exposure (small):** any time the cached first name is out of date when a screen with an owner picker is saved
  (name changed on another device / tab, the Last year 1040 import filling Identification, a slow first name load), the save itself
  refreshes the names and the just-saved screen asks "Leave without saving?". Same for every screen whose p-select labels come
  from `OwnerNamesService` (grep `taxpayerLabel()`: 100+ screens).
- **Likely fix:** have the snapshot read a p-select by its VALUE, not its label (e.g. a `data-value` attribute bound to the
  model, or read the hidden native value PrimeNG keeps), so relabeling is never a change; or, narrower, when the names change and
  a screen was clean just before, re-take its values (`untouch` when not dirty). Cheapest guard: the owner-names reload after a
  save could skip setting the signals when the names did not change - but that does not cover a real name change.
- **FIXED (ui 34e4b24)** - the snapshot reads a PrimeNG Select / MultiSelect by its chosen value (mirrored onto the host as `data-unsaved-value`), not its label.

## R26ai-e2e-4 (APP BUGS, low; fixed in ui fcd19da + f077446): two 400 patterns in the dev log of the e2e run

Correlated by requestId in dev3.log (WARN from BadRequestExceptionMapper and the RequestLoggingFilter start/end of the same request).

- **30 x "Bad request: Unsupported personal form id."** - every one is `GET /api/personal/employment-taxpayer` (400). Caller: the UI
  Other incomes screens (`form-other-incomes-taxpayer.component.ts` / `-spouse`, `loadInmateWages`) read
  `this.link('employment')` = `employment-taxpayer` / `employment-spouse` - the sidebar ids. The Employment screen saves
  `employment-income-taxpayer` / `employment-income-spouse` (both in PersonalResource's allow-list). The 400 was swallowed, so
  `inmateWagesOnEmployment` stayed 0 and the warning "$X of wages while incarcerated is already on the Employment screen" on
  Schedule 1 line 8u never showed. Fix: read `link('employment-income')`. Not an e2e spec issue - any spec opening Other incomes
  triggered it.
- **147 x "No spouse identification on file - save the spouse's identification form before enabling MFS"** - every one is
  `POST /api/tax-return/optimize/joint-vs-separate` (400). Caller: the UI topbar "Compute return" (`app.topbar.ts` ->
  `TaxReturnService.runOptimizer`), which ran the joint-vs-separate comparison after EVERY successful compute, so each
  household with no spouse on file got the 400 (the 2026-09-20 backend change had already turned this from a 500 into a 400
  but left the UI calling). The error was swallowed by the caller but kept in MultiReturnService.errorMessage, which the Form
  1040 page's comparison panel (and the persistent-MFS panel) display - a single filer saw "No spouse identification on file ..."
  on the Form 1040 page. First fix (fcd19da) gated on an MFJ/MFS filing status; per the coordinator (a married head-of-household
  filer, the HOH-split feature, would lose the automatic comparison) it was replaced by f077446: `runOptimizer` runs whenever a
  spouse identification is on file - the backend's own precondition - whatever the filing status.
  `OwnerNamesService.spouseOnFile()` reads the spouse identification that service already loads for headings (refreshed after
  every personal save; no extra request when cached); TaxReturnService reads it through the injector at call time (avoids the
  OwnerNamesService -> PersonalDataService -> TaxReturnService DI cycle). The panel's own button still runs it on request.
- **Tests:** `form-other-incomes.inmate-wages.r26ai-e2e-4.spec.ts` (taxpayer/spouse ask employment-income-*, $1,200 shown),
  `tax-return.service.optimizer-gate.r26ai-e2e-4.spec.ts` (Single with no spouse -> not called; spouse on file + HOH -> called;
  spouse on file + MFJ -> called; spouseOnFile false for {} / blank answers, true for a saved spouse); full UI unit suite 1333
  pass; npm run build OK. No backend / migration change.
- **e2e to rerun:** `line8-other-incomes.spec.ts`, `employment-form4852-inmate-link.spec.ts`, `optimizer-joint-vs-separate.spec.ts`,
  `mfs-depreciation-home-office-and-optimizer-se.spec.ts`, `multi-return-full-household.spec.ts`, `hoh-split-filing.spec.ts`, plus
  any spec that clicks Compute return (e.g. `line1z-total-wages.spec.ts`); then the dev log should show neither pattern.

## Verification of the UI fixes 34e4b24 / fcd19da / f077446 (2026-12-10)

- Run of 11 specs (line1h-other-earned-income, unsaved-changes-entry-points, header-dialogs, medicaid-waiver-screen,
  line8-other-incomes, employment-form4852-inmate-link, optimizer-joint-vs-separate, mfs-depreciation-home-office-and-optimizer-se,
  multi-return-full-household, hoh-split-filing, line1z-total-wages): 134 passed.
- R26ai-e2e-3 closed by the app fix alone: the two corrective-distribution tests WITHOUT the spec's reload-after-seed
  (temporary local edit, reverted) passed 10/10 (5 repeats each, no retries); before the fix 7/10 failed. The spec keeps the reload.
- dev3.log lines written during the run (30,360): 0 "Unsupported personal form id", 0 "No spouse identification on file", 0 5xx.

## R26ai-e2e-5 (APP BUG, low): PUT /api/ui/last-page answers 500 when the row is deleted under it (reset / DELETE racing the save)

- **Seen:** dev4.log (be 611b88a7) once during the review26aj batch (209 passed - the UI ignores the failed remember-the-page
  call): `REQUEST end method=PUT path=/api/ui/last-page status=500`, logged by `DataValueExceptionMapper` "Persistence error",
  `jakarta.persistence.OptimisticLockException: Unexpected row count (expected row count 1 but was 0) [update user_ui_state ...
  where uid=?]`.
- **Cause:** `C:/us-tax/us-tax-be/src/main/java/com/ustax/microservices/UiStateResource.java:68-82` reads the row
  (`UserUiState.findById(uid)`, line 72), changes it and flushes an UPDATE at commit. If the row is deleted between the read and the
  commit - by `DELETE /api/user-data/reset` (`UserDataBulkDelete.java:64` deletes `user_ui_state`), by `DELETE /api/ui/last-page`
  (line 89), or by a second tab's request - the UPDATE touches 0 rows and Hibernate throws. In e2e it is `clearUserData` racing the
  last-page PUT the app sends on every screen change; a real user can hit it with two tabs (one resetting / forgetting).
- **Repro:** fire `PUT /api/ui/last-page` and `DELETE /api/user-data/reset` for the same account at the same moment (loop a few
  times); one PUT comes back 500.
- **Likely fix:** make the save an upsert - a native `INSERT ... ON CONFLICT (uid) DO UPDATE` - or catch the
  `OptimisticLockException` / `StaleObjectStateException` in that endpoint and answer 204 (it is a best-effort "remember the page";
  losing one write is fine, a 500 in the log is not).
- **FIXED (be 076f745d)** - the save is one `INSERT ... ON CONFLICT (uid) DO UPDATE ... RETURNING` (no read first), so a row deleted under it is re-inserted; a missing taxYear keeps the remembered year; same response shape. UiStateResourceTest (3 new tests).

## R26ai-e2e-5 fix verified (be 076f745d) + R26ai-e2e-6 (APP, low): the upsert lets a last-page save that races a reset bring the old page back

- **Verified:** dev6.log, start-page + header-dialogs + unsaved-changes-entry-points + get-started: 32 x `PUT /api/ui/last-page
  status=200`, 0 5xx, 0 SQL errors (the INSERT ... ON CONFLICT ... RETURNING runs on Postgres). 22 passed, 1 flaky.
- **The flaky one (R26ai-e2e-6):** `C:/us-tax/us-tax-be/e2e/tests/get-started.spec.ts:272` - after `clearUserData` and a reload the
  app opened **Identification** (the page the previous test left) instead of Get started, so `get-started-steps` was not on the
  page. dev6.log shows why: `PUT /api/ui/last-page` started 14:21:32.691, `DELETE /api/user-data/reset` ended 14:21:32.797, the PUT
  ended 14:21:32.806 with 200 - the upsert re-created the `user_ui_state` row the reset had just deleted, with the old page. Before
  076f745d the same race was the 500 of R26ai-e2e-5 (and the old page was lost, which is what the reset wants). The test passed on
  retry and 6/6 alone; it is a race, not a spec error.
- **Real-user exposure:** small - the reset is the "clear my data" path (and e2e); a remember-the-page call in flight at that moment
  brings the cleared account back to the last screen. Same for `DELETE /api/ui/last-page` racing a PUT.
- **Likely fix (pick one):** the UI stops sending last-page PUTs once a reset / forget has started (and drops any queued one); or the
  reset bumps a per-account generation that the last-page PUT carries and the upsert checks (`... ON CONFLICT DO UPDATE ... WHERE
  generation = :g`, and no insert when the account's generation moved on); or the e2e `clearUserData` helper waits for network idle
  before calling the reset (spec-side mitigation only).
- **FIXED (ui 184dd01, be 9823a107, V741):** generation token. The reset and DELETE /api/ui/last-page empty the row and bump
  `user_ui_state.generation` (no DELETE); GET returns it; the UI PUT carries it and the upsert's DO UPDATE has `WHERE generation = :g`,
  so a save that raced the reset (or a second tab opened before it) changes nothing, whichever order the row lock gives. A PUT
  answered `{}` stops that tab's saves until the next load. A PUT without a generation saves unconditionally (API callers).
