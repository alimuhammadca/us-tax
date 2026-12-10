# review26aj - UI commits after review26ai (adversarial, read-only)

Scope: us-tax-ui c646f1d, dbb53ae, 0d88ece, 1b0d9ca, 9efbbc3, 34e4b24, fcd19da, f077446. Read against PrimeNG 21.0.2 sources in
node_modules and the backend (OptimizerService, TaxReturnV2LifecycleService.ensureSpousePerson, VerifiedAccountFilter.checkExempt,
PersonalResource.getForm, IdentificationMapper). No code run, no edits.

Summary: 34e4b24 holds up on every probe asked about (details under "Checked, clean"). fcd19da's form id is right for both
people. The real findings are in f077446 (what the widened optimizer gate now shows a head-of-household / single household),
its cache, and two leftovers in the phone flows (1b0d9ca, 9efbbc3).

---

## R26aj-ui-1 (medium; owner decision) - f077446 runs the comparison for HOH / Single households, and the panel then labels their own tax "Joint (MFJ)"

- **Where:** `us-tax-ui/src/app/service/tax-return.service.ts:512-513` (gate is now "spouse identification on file", any
  filing status); `us-tax-ui/src/app/components/optimizer-comparison-panel.component.ts:65,89` (column "Joint (MFJ)",
  "Recommendation: file jointly (MFJ)"); backend `OptimizerService.compareJointVsSeparate` lines 76-106 - the "MFJ" figure is
  `computeService.prepare(primary.taxReturnId)`, i.e. the primary return computed under **the household's own filing status**.
  Nothing forces it to MFJ (MfsFormScoper only overrides the MFS legs).
- **Failure:** a married filer who lived apart and files Head of household (the case f077446 was widened for) clicks Compute
  return. The comparison now runs automatically, and the Form 1040 page shows "Joint (MFJ): $4,100" - which is really the
  **HOH** tax - next to the two separate returns, then "Recommendation: file jointly (MFJ)". The married-filing-jointly tax
  was never computed. Same for a household that switched to Single after typing a spouse's identification (the spouse row is
  not deleted): every Compute return now also runs three extra computes and shows a Single-vs-MFS table labelled MFJ.
  Before fcd19da this happened too (the optimizer ran after every compute); fcd19da stopped it, f077446 brought it back on
  purpose for HOH.
- **Fix (pick per decision):** (a) gate the automatic run on MFJ/MFS as fcd19da did (the panel's own button stays for
  everyone); or (b) keep HOH, but have the backend compute an actual MFJ version of the primary (status forced to MFJ) and
  return the primary's real status so the panel can label the first column "Your return (Head of household)" vs "Joint" vs
  "Separate". At minimum, the panel should label the first column with the primary's actual filing status.
- **Owner decision needed:** yes. Plain words: "When someone is married but files as Head of household, should the app
  automatically show a joint-vs-separate table after each Compute? Today the table's 'Joint' column would really be their
  Head-of-household tax." Example: HOH tax $4,100, joint tax (never computed) $3,600, separate $5,000 - the table shows
  'Joint $4,100' and recommends joint, so the user never learns joint would save $500 more. Changes: the Form 1040 tax-return
  form's comparison panel only.
- **FIXED 2026-12-10 (be 611b88a7, ui 07b8912; coordinator: no owner decision - the panel promises a joint figure, so a real one is computed):** the comparison's joint figure is now the household computed as married filing jointly (`JointComparison.run` around the first compute; the compute's household forms map reads Filing status = MFJ and drops `filing-status-spouse`; nothing saved, saved forms untouched; an MFJ household computes as before). When a joint return is not possible (not married, qualifying surviving spouse, spouse died before the year, nonresident spouse not treated as a resident, or a non-overrideable hard stop on the joint compute) the result has `jointAvailable=false`, recommendation `JOINT_NOT_AVAILABLE` and a plain-words reason the panel shows instead of a table. The result carries `householdFilingStatus`; the panel's columns read "Married filing jointly" and "Married filing separately (both returns)" (each spouse's separate return as rows under it) and, for a non-joint household, says the joint figure is the household figured jointly. Tests: OptimizerJointFigureTest (finding example HOH $4,100 / joint $3,600 / separate $5,000 -> joint column $3,600, recommendation MFJ; MFJ household unchanged; separate cheaper than the real joint -> MFS; not-possible cases), JointComparisonComputeTest (real compute: HOH household in the joint run = the same household saved as MFJ), panel spec.

## R26aj-ui-2 (low) - spouseOnFile caches a failed load as "no spouse" until the next personal save

- **Where:** `us-tax-ui/src/app/service/owner-names.service.ts:65-66,76-77` (each form fetch `.catch(() => null)`, then
  `loaded = true`), `:92-95`.
- **Failure:** the spouse identification GET fails once (a 503 from the account check, a timeout, a 500) during the
  names load at page start. `spouse` is null, `spouseOnFileSignal` is set false and `loaded` is set true. Every Compute return
  for the rest of the session then skips the comparison silently for a married-filing-jointly couple, until some personal
  save bumps `personalData.updated`. Before f077446 the gate did not depend on this best-effort heading loader (whose failures
  only cost a "you"/"spouse" fallback label).
- **Fix:** keep `loaded = false` (or a separate `spouseKnown = false`) when the spouse fetch failed, so `spouseOnFile()` loads
  again; or when the load failed, let `runOptimizer` fall back to the old status check (MFJ/MFS -> run).
- **Owner decision:** no.
- **FIXED 2026-12-10 (ui d9d54c7):** a failed identification read is not cached (`loaded` stays false, the next call reads again); `spouseOnFile()` answers `null` (unknown) and `runOptimizer` then decides by the filing status (married filing jointly / separately run). Spec: owner-names.service.r26aj-ui.spec.ts.

## R26aj-ui-3 (low) - a reload already in flight when the spouse identification is saved is not repeated

- **Where:** `us-tax-ui/src/app/service/owner-names.service.ts:33-42` - the refresh effect reloads only `if (this.loaded ...)`.
  While a load is in flight `loaded` is false, so a save during it is dropped; the in-flight GET may have read the data from
  before the save, and it then sets `loaded = true` with it.
- **Failure:** a screen that saves two personal forms in a row (the first save starts a names reload, the second - the spouse
  identification, e.g. through the Last year 1040 import's `notifyChanged` path or a two-PUT save) lands while the reload is
  out. The cache keeps "no spouse"; the next Compute return skips the comparison (and headings keep "spouse"). Narrow window,
  but it is now on the compute path, not just a heading.
- **Fix:** a generation counter: the effect always bumps it; a load that finishes with an older generation than the current
  one starts another load instead of setting `loaded = true`.
- **Owner decision:** no.
- **FIXED 2026-12-10 (ui d9d54c7):** every personal save bumps a generation counter; a read that started before the save reads again (up to 4 reads) instead of being kept. Spec: owner-names.service.r26aj-ui.spec.ts (save lands while the first read is out -> second read, spouse found).

## R26aj-ui-4 (low) - the UI "spouse on file" test is not the backend's precondition

- **Where:** UI `owner-names.service.ts:76` (some saved field of identification-spouse / legacy `spouse` is non-blank, this
  year); backend `TaxReturnV2LifecycleService.ensureSpousePerson` (a `person` row with role spouse, OR any `pf_identification`
  row for the spouse **in any tax year**, blank or not).
- **Failure:** a spouse identification saved with every box blank (the screen saves partial data, so the row exists), or a
  spouse `person` row left by an earlier MFS enable: the backend would compare, the UI skips it. The reverse (UI true, backend
  400) is not reachable, so the failure mode is only a missing automatic comparison - which is why this is low.
- **Fix:** if R26aj-ui-1 keeps the spouse-based gate, ask the backend (e.g. a `spouseOnFile` flag on the compute response) instead
  of re-deriving it in the UI.
- **Owner decision:** no.
- **FIXED 2026-12-10 (ui d9d54c7), partly:** separate returns already enabled (an `mfs_head` return in the list) now also run the automatic comparison. Remainder (documented in OwnerNamesService.spouseOnFile): a spouse identification saved with every box blank reads as `{}` like no row, and a spouse `person` row left by an earlier enable is not visible to the UI - for those the automatic comparison is skipped (no wrong figure; the panel's button still runs it). Spec: owner-names.service.r26aj-ui.spec.ts.

## R26aj-ui-5 (medium) - a phone change whose old-phone removal never finishes leaves two phones, and sign-in texts the OLD one

- **Where:** `us-tax-ui/src/app/account/account-dialog.component.ts:192` (`phoneFinish` lives only in the component instance);
  `us-tax-ui/src/app/service/auth.service.ts:279` (sign-in sends the code to `resolver.hints[0]`, the first-enrolled factor);
  `account-dialog.component.ts:294` (the re-sign-in in the dialog also uses `hints[0]`).
- **Failure:** the user changes the phone; the new phone is enrolled and the profile saved, but the removal of the old phone
  fails (network). The 'finish' step offers Try again - but if the user reloads the page, is signed out by the 1-hour
  inactivity logout, or simply signs out before pressing it, `phoneFinish` is gone. Both phones stay enrolled with no screen
  that ever removes the old one. Every later sign-in texts the code to `hints[0]` = the OLD phone, while the profile and the
  account dialog say the new number. If the old phone was given up (the usual reason to change it), the user is locked out.
- **Fix:** on opening the account dialog (and/or after sign-in), when more than one phone factor is enrolled, offer to remove
  the ones whose number is not the profile's phone (a fresh re-sign-in is already required there). And at sign-in pick the
  hint whose `phoneNumber` matches the profile phone (fall back to `hints[0]`), or let the user choose.
- **Owner decision:** no (only the wording of the "remove your old phone" prompt).
- **FIXED 2026-12-10 (ui d4569c2, with R26aj-ui-5):** sign-in (and the re-sign-in in Profile settings) texts the code to the
  NEWEST enrolled phone (`pickPhoneHint`, by enrollment time) instead of `hints[0]`. Deviation from the suggested 'match the
  profile phone': the profile cannot be read before the code step (the server needs the second-step token), and it still holds
  the old number when the change stopped before the profile save - the newest phone is always the one the user confirmed last.
  Opening Profile settings with two phones enrolled finishes the change through the existing 'finish' step and its texts: the
  profile gets the newest phone if it lacks it, then the old phone is removed; when Firebase wants a recent sign-in for the
  removal, the dialog asks for the password + code (to the new phone) and then removes it. A normal phone change is unchanged
  (code to the old phone, then to the new one). Specs: auth.service + account-dialog.

## R26aj-ui-6 (low) - a failure between enroll and the first token refresh is shown as a code error

- **Where:** `us-tax-ui/src/app/service/auth.service.ts:331-332` (`mfa.enroll(...)` then `user.getIdToken(true)`, both inside
  `enrollNewPhoneFactor`); `account-dialog.component.ts:340-341` sets `phoneFinish` only after it returns.
- **Failure:** enroll succeeds, the forced refresh fails (network). `enrollNewPhoneFactor` throws, `phoneFinish` is never set,
  and the user sees "Verification failed. Please try again." Re-entering the same code fails (the verification is used). The
  new phone is enrolled, the old one too, the profile still has the old number - the R26aj-ui-5 state, with no Try again.
- **Fix:** return the old ids before the refresh (or set `phoneFinish` from a callback right after `enroll`), and let
  `finishPhoneChange` do the refresh as its first step so it is retried by Try again.
- **Owner decision:** no.
- **FIXED 2026-12-10 (ui d4569c2):** `enrollNewPhoneFactor` no longer refreshes the token; `finishPhoneChange` does it
  (`refreshIdToken`) as the first step of the profile save, so a failed refresh lands on 'finish' with Try again.

## R26aj-ui-7 (low) - 9efbbc3: after the phone is enrolled, a failed profile save is shown as "Verification failed"

- **Where:** `us-tax-ui/src/app/auth/auth-verify-code.component.ts:281-285` with the catch at `:288-289`;
  `auth.service.ts:404-422` (`saveProfile` uses `fetch`, so the account-check interceptor never sees it; a non-OK answer only
  `console.warn`s, a network failure throws).
- **Failure (a):** the ordering is now right (token refresh before the profile save; `/profiles/me` is exempt only while no
  phone is enrolled, `VerifiedAccountFilter.checkExempt`). But if `ensureSecondStepToken` fails or returns false, the save goes
  out without the mark, gets the 403 `second_step_sign_in_required`, is logged to the console only, and the user is sent to
  /app where the first API call shows "Please sign in again". Acceptable (the sign-up page saved the same profile earlier), but
  nothing tells the user the profile save failed.
- **Failure (b):** `fetch` rejects (offline) after `completePhoneEnrollment` already enrolled the phone: the catch shows
  "Verification failed. Please try again."; retyping the code fails (already used). The user is stuck on the code page until
  a reload (the guard then lets the enrolled account in). This existed before 9efbbc3; the reorder kept it inside the same try.
- **Fix:** once enrollment / MFA resolution succeeded, treat the profile save as best-effort: wrap it in its own try/catch and
  navigate on regardless (the profile from sign-up is already on file), or show a specific "your phone is set up; we could not
  save your profile" note.
- **Owner decision:** no.
- **FIXED 2026-12-10 (ui a81d55f):** the profile save after the sign-up code is best-effort (tried twice, `saveProfile` now
  returns whether the server took it); on failure the app still opens and a plain note says the phone is set up but the profile
  was not saved (check Profile settings). Spec: auth-verify-code.

## R26aj-ui-8 (info) - 34e4b24 pulls MultiSelect into the initial bundle for a component no screen uses

- **Where:** `us-tax-ui/src/app/service/unsaved-changes.service.ts:4-5`. The service is imported by `app.config.ts`
  (interceptor), so `primeng/select` and `primeng/multiselect` are now eager. A grep of `src/` finds no `p-multiselect` /
  `MultiSelectModule` anywhere except this import (0 of 134 selects are multi-selects).
- **Effect:** extra JS in the initial chunk against a bundle budget that is at its limit (12 MB error). No functional issue.
- **Fix:** drop MultiSelect from the patch (and from `SELECT_HOSTS`) until a screen uses one, or patch
  `BaseEditableHolder.prototype.writeModelValue` once (covers every PrimeNG input, eager anyway) and filter by host tag.
- **Owner decision:** no.
- **FIXED 2026-12-10 (ui 13f374f):** MultiSelect is no longer imported or patched (and dropped from SELECT_HOSTS); only Select
  is mirrored. Spec: unsaved-changes.service (MultiSelect prototype untouched).

## R26aj-ui-9 (info) - object-valued select values: two hazards, no current screen exposed

- **Where:** `unsaved-changes.service.ts:329-337` (`selectValueText`).
- (a) A circular object (JSON.stringify throws) falls back to `String(value)` = "[object Object]": any two such values read
  the same, so a real pick change would read as no change. (b) Objects with the same fields in a different key order (a
  loaded value vs an option object) read as different, so a re-pick of the same option reads as an edit.
- **Exposure today:** none. All 134 `p-select`s bind `ngModel`, 128 set `optionValue`, and the 6 without it use string or
  number options (relationships, countries, dependent names, years). A number picked over a loaded string ("2023" vs 2023)
  reads equal, which is the right answer.
- **Fix (cheap hardening):** on a stringify failure return `null` (so `valueOf` falls back to the shown label) instead of
  "[object Object]".
- **Owner decision:** no.
- **FIXED 2026-12-10 (ui 97a49b7):** `selectValueText` sorts plain objects' keys and returns null for a circular / non-plain /
  non-finite value; the mirror then removes the attribute so the label is read. Spec: unsaved-changes.service.


---

## Checked, clean

- **34e4b24 mechanics (PrimeNG 21.0.2):** `writeModelValue` is inherited from `BaseModelHolder`; the patch shadows it on
  `Select.prototype` / `MultiSelect.prototype` (separate classes, separate flags, so no double wrap). Both paths reach it:
  `writeValue -> writeControlValue(v, this.writeModelValue.bind(this))` binds at call time (the patched method), and the
  user's pick goes `onOptionSelect -> updateModel -> writeModelValue` (Select) / `updateModel -> writeValue` (MultiSelect);
  `clear()` writes null -> "". `this.el` is `BaseComponent`'s `inject(ElementRef)`, the host `<p-select>` that also carries
  class `p-select`, so `closest(SELECT_HOSTS)` from `.p-select-label` finds it. Missing method -> `continue` (label fallback,
  safe). No SSR target in angular.json, so the module-level `instanceof Element` is safe; jsdom/karma have `Element`.
- **null/undefined:** read as `value:` (not the label) - consistent across snapshots.
- **Recycled / recreated selects (p-table rows, `*ngIf`):** each instance writes its own host; a new host gets the attribute on
  ngModel's setup `writeValue`; a destroyed host takes its attribute with it. The only window without the attribute is
  ngModel's microtask before the first write, during which the label is read - same as before the fix.
- **MultiSelect order:** a re-ordered array reads as an edit, but no screen uses MultiSelect (R26aj-ui-8).
- **Other select-like components still read by label:** none in `src/app` (no autocomplete / listbox / selectbutton /
  treeselect / cascadeselect / dropdown); 0 `p-select` without `ngModel`.
- **fcd19da:** `link('employment-income')` gives `employment-income-taxpayer` / `-spouse` (`link()` at
  form-other-incomes-spouse.component.ts:374-375), exactly what the Employment screens save
  (form-employment-spouse.component.ts:871/1155); both are in PersonalResource's allow-list. The 8u warning reads
  `inmateWagesAmount`, which the Employment screen sets only when "has inmate wages" is Yes with W-2s picked and clears
  otherwise (form-employment-taxpayer.component.ts:1320-1347), so no stale amount drives the warning.
- **f077446 injector:** `inject(Injector)` in a root service is the root injector; `get(OwnerNamesService)` (providedIn
  root) at call time avoids the construction cycle and cannot throw short of a destroyed app; `loadIfNeeded` swallows its
  own errors, so the un-try'd `await` in `runOptimizer` cannot reject. First compute after page load: the constructor
  already started the load and `spouseOnFile()` awaits it - no skipped comparison from "not loaded yet". Spouse saved then
  Compute clicked at once: the `updated` effect runs in the save's change detection, long before the compute round trip ends,
  so `spouseOnFile()` awaits the fresh load (except the in-flight case, R26aj-ui-3).
- **9efbbc3 order:** token refresh, then `PUT /profiles/me` - matches `checkExempt` (claim present -> pass; enrolled phone
  without claim -> 403). The account-check interceptor is not involved (`saveProfile` uses `fetch`).
- **c646f1d:** second `confirmLeave` while one is pending -> false; `pendingLeave` is cleared in `finally` before the first
  caller resumes, so a guard/second call after the answer is not wrongly refused. `addEntry`'s `adding` flag is reset in
  `finally` on every path.
- **0d88ece:** `(!!sp && tin === sp) === isSpouse` fixes the `'' === false` case; the last-four name check applies only to
  non-head/non-spouse matches, as in ReturnStatementOwners.nameFits. Port not diffed line-by-line against the Java.
- **dbb53ae:** read for its interaction with 34e4b24 only (`valueOf` / `valuesNear` / `snapshot(root, asBefore)`): the
  value attribute is read through the same `valueOf`, so load-time edits of a select compare by value too.
