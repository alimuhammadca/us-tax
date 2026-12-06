# Findings - step 26a: Form 1040 lines 7a / 7b, Schedule D, Form 8949, mappings 1099-B / 1099-DA / 2439 / 1099-CAP

Analysis only (parallel step); no code changed. Paths relative to `C:/us-tax`. `TRCS` =
`us-tax-be/src/main/java/com/ustax/microservices/TaxReturnComputeService.java`; `CGLC` = `.../CapitalGainLossComputations.java`;
`MS` = `us-tax-be/src/main/java/com/ustax/microservices/`. Line numbers as of 2026-12-06.

Context: the 2026 Schedule D and Form 8949 drafts are word for word the 2025 forms (year only); the 2026 Schedule D / Form 8949
instructions are not published (the 2025 editions are in `docs/books/2026/`). 2026 changes found: Form 1099-DA basis mandatory for
covered digital assets (acquired after 2025); Form 1099-B address boxes split; Schedule 1 line 8v for digital-asset ordinary income;
EIC investment income limit $12,200. All 2025 deviations for these files (D-7a-*, D-sch-d-*, D-8949-*, D-1099-b-*, D-1099-da-*,
D-2439-*, D-1099-cap-*) were fixed in October 2026 and still hold.

---

## D26-7a-1 - blank / last-4 TIN capital statements dropped when the capital screen is unanswered

- **Severity:** wrong tax amount (silent omission).
- **IRS:** `docs/books/2026/i1040sd.pdf` (2025 ed.) p. 2: "Enter on Schedule D, line 13, the total capital gain distributions paid to
  you during the year"; p. 6 (Form 2439 box 1a to line 11); `i8949.pdf` p. 1: "If you receive Form 1099-B ... always report the
  proceeds ... in column (d)". Recipient copies "may show only the last four digits of your TIN" (`docs/IRS-Forms/2026/f1099cap.pdf`
  p. 3; same text on f1099da p. 5, f1099b p. 5).
- **Code now:** person gate `TRCS:23185-23206` returns nothing unless the person answered Yes, the capital form has data, or an own
  statement exists; "own" is `CapitalOwnStatements.any` (`MS/CapitalOwnStatements.java:28-44`), an **exact** full-SSN compare - a
  last-4 TIN ("XXX-XX-6789" -> "6789") or a blank TIN does not count. 1099-B / 1099-DA rows: `belongsToEitherCapitalPersonByKey`
  (`TRCS:24774-24808`) returns false for a blank TIN when neither person answered Yes. Result: a single filer who uploads a Form
  1099-DIV with box 2a and a masked TIN and never opens the Capital gain or loss screen gets no line 7a; a 2439 with a masked TIN loses
  box 1a while box 2 is still credited on Schedule 3 line 13a (`TRCS:43217`, unfiltered by the gate).
- **Fix:** (1) `CapitalOwnStatements.any`: pass taxpayer and spouse SSNs and the side; resolve each TIN with
  `LowIrsFixesChunk1.resolveTruncatedTin(tin, taxpayerSsn, spouseSsn)`; treat a blank TIN as the taxpayer's on the taxpayer pass (the
  lists are already this return's - `ReturnStatementOwners` drops blanks on the MFS spouse leg / dependent return). (2)
  `belongsToEitherCapitalPersonByKey`: when `recipientTin == null` and neither answered, return true (taxpayer). (3) Keep the explicit
  No path (`CAPITAL_ANSWERED_NO_WITH_CAPITAL_DETAIL`) unchanged - only the unanswered (null) case changes; use `!Boolean.FALSE` on the
  answer, not `hadCapital`.
- **Tests:** unit - single, no capital form, taxpayer SSN 123-45-6789, Form 1099-DIV `recipientTIN` "XXX-XX-6789",
  `totalCapitalGainDistributionsAmount` 500 -> line 7a 500, `line7bScheduleDNotRequired` true. Single, no capital form, 1099-B blank
  TIN, short-term, basis reported, proceeds 1,000, basis 400 -> Schedule D line 1a (h) 600, line 7a 600. Form 2439 TIN "XXX-XX-6789"
  box 1a 1,000 box 2 210 -> Schedule D line 11 1,000 and Schedule 3 line 13a 210.
- **Owner decision needed:** no.

## D26-7a-2 - "Ordinary" box (1099-B box 2 / 1099-DA box 6)

- **Severity:** wrong form display (proceeds missing from Form 8949; amount on the wrong Schedule 1 line); an ordinary loss treated as
  capital can change the tax (low).
- **IRS:** `i1040sd.pdf` p. 10: lines 1a / 8a only if "The Ordinary box in box 2 on Form 1099-B isn't checked" / "box 6 on Form
  1099-DA isn't checked". `i8949.pdf` p. 1 (always report the 1099 proceeds in (d)); p. 5 and p. 11-12 (contingent payment debt
  instrument: gain is ordinary - code O, negative (g), report as interest; loss ordinary up to prior OID inclusions - code O). `i1099b.pdf`
  p. 11 / `i1099da.pdf` p. 9: Ordinary means "all or a portion of the gain or loss may be ordinary" (contingent payment debt, section 988).
  `i1040gi.pdf` p. 19, 96 (2026): ordinary income in connection with digital assets not reported elsewhere goes on Schedule 1 line 8v.
- **Code now:** `TRCS:23365-23368` (1099-B) and `:23511-23514` (1099-DA): an Ordinary row with a gain is `continue`d - no Form 8949
  row; `CapitalStatementCharacter.ordinaryGains` (`TRCS:5322-5335`) adds the gain to Schedule 1 line **8z** for both forms. An Ordinary
  row with a loss becomes a plain row and is `directScheduleDEligible` (box A/D/G/J, no code) -> Schedule D line 1a / 8a; no advisory,
  although `MS/CapitalStatementCharacter.java:12-14` says "a loss stays on Form 8949 with an advisory".
- **Fix:** in both builders, for an Ordinary row: keep the row; set `directScheduleDEligible` false. Gain: add code "O" and adjustment
  -gain (h = 0) and keep `ordinaryGains` adding the gain (1099-B to line 8z as now; 1099-DA to `otherIncomeDigitalAssets8v` / Schedule
  1 line 8v instead of 8z - `MS/Schedule1Computations.java:656`). Loss: keep the row, add a non-blocking advisory
  `ORDINARY_BOX_LOSS_REVIEW` ("the broker checked Ordinary; if this is a contingent payment debt instrument, part of the loss is
  ordinary - use code O on the statement's corrections").
- **Tests:** 1099-B short-term, basis reported, `ordinary` true, proceeds 1,000, basis 800 -> Form 8949 box A row code O, (g) -200,
  (h) 0; Schedule D line 1a blank, line 1b (d) 1,000 (e) 800 (g) -200 (h) 0; Schedule 1 line 8z item 200. 1099-DA `copyA_box6_ordinary`
  true, gain 300 -> Schedule 1 line 8v 300, line 8z unchanged. 1099-B Ordinary loss proceeds 500 basis 800 box A -> on Form 8949 box A
  (not line 1a), advisory present.
- **Owner decision needed:** no (no field added; rows and Schedule 1 line placement only).

## D26-7a-3 - joint-carryover advisory names the wrong year

- **Severity:** text only.
- **IRS:** `i1040sd.pdf` p. 10 - the carryover from a joint return goes only to the spouse who had the loss (read one year on for 2026).
- **Code now:** `TRCS:3907-3911` `CAPITAL_LOSS_CARRYOVER_JOINT_PRIOR_YEAR`: "... long-term capital loss to 2025. ..." (hard-coded).
- **Fix:** "to " + `ReferenceData.computeYear()`.
- **Test:** MFS return, prior-year joint return with next-year carryover 1,000 / 2,000 -> flag message contains "to 2026".
- **Owner decision needed:** no.

## D26-7a-4 - married filing separately: the other spouse's 1099-B / 1099-DA still read in six places

- **Severity:** wrong tax amount for (c); wrong form display / false blocks for the rest.
- **IRS:** each spouse reports only their own income on a separate return (Pub. 17 p. 24, as cited in `ReturnStatementOwners`);
  `i1040sd.pdf` p. 10 (QOF question is about your disposal); `i1040gi.pdf` p. 19 (digital asset question is about you).
- **Code now:** `form1099BEntries` / `form1099DaEntries` are loaded with `ownEntriesBeforeSplit` (`TRCS:3654-3661`), which keeps the
  other spouse's statements on an MFS return for the community-property split; `CommunityProperty.withCommunityPropertySplit` returns
  them unchanged when the state is not community property (`MS/CommunityProperty.java:40-51`) and keeps the original next to the share
  copy when it is. Rows are filtered (`excludeSsn`), but these reads are not:
  (a) Schedule D QOF question - `CGLC:727` `LowIrsFixesChunk2.qofDisposedThisYear(..., form1099BEntries, form1099DaEntries)`;
  (b) `CapitalBasisMissing.flag(form1099BEntries, ...)` `TRCS:23390` and `(form1099DaEntries, ...)` `:23536` (blocking-overrideable);
  (c) 1099-DA box 1h market discount to this return's Schedule B / line 2b - `TRCS:4388` (the 1099-B call at `:4385` is filtered with
  `filterK1EntriesForMfs`, the 1099-DA one is not; that helper reads `recipientTIN`, the 1099-DA key is `copyA_recipient_tin`);
  (d) `DigitalAsset1099Da.checkCodes(form1099DaEntries, ...)` `TRCS:23535` (blocking-overrideable);
  (e) `DigitalAsset1099Da.checkQuestion(digitalAssets, form1099DaEntries, ...)` `TRCS:5959` (blocking-overrideable);
  (f) `DigitalAsset1099Da.flagCreatorSales(form1099DaEntries, ...)` `TRCS:5960` (advisory).
- **Fix:** one helper (e.g. in `CapitalStatementCharacter` or a new small class) `withoutOtherSpouse(entries, tinKey, mfsOtherSpouseSsn)`
  that drops entries whose normalized TIN equals the other spouse's SSN (share copies carry the filer's TIN, so they stay). Apply it to
  the lists passed in (a)-(f): in `CGLC` before `qofDisposedThisYear`; inside the two builders before `CapitalBasisMissing.flag` /
  `checkCodes` (they already receive `excludeSsn`); at `TRCS:4388` (key `copyA_recipient_tin`); at `TRCS:5959-5960`.
- **Tests:** MFS (no community property), taxpayer 111-11-1111, other spouse 222-22-2222. Other spouse's 1099-DA with box 1h 100, proceeds
  1,000, basis blank, box 3b QOF true; this filer's digital-asset answer No; this filer has a 1099-B of his own (proceeds 500, basis 300)
  -> this return: no Schedule B market-discount item, no `CAPITAL_SALE_BASIS_BLANK`, no `DIGITAL_ASSET_QUESTION_CONFLICTS_WITH_1099DA`,
  Schedule D QOF question No.
- **Owner decision needed:** no.

## D26-1099-cap-1 - Form 1099-CAP: no prompt to report the gain

- **Severity:** wrong tax amount possible (silent omission); fix is an advisory.
- **IRS:** `docs/IRS-Forms/2026/f1099cap.pdf` p. 3: "Report any gain from the exchange on Form 8949. However, you cannot claim a (loss)".
- **Code now:** `MS/Form1099CapCheck.java:24-58` only blocks a loss row; with no row for the exchange nothing is said.
- **Fix:** in `Form1099CapCheck.check`, when no own typed row matches `exchangeRow(...)` and no 1099-B of the person has
  `dateSoldOrDisposed` = box 1 (pass the 1099-B list from `crossCheckSpecialtyCapitalStatements`, `TRCS:11491-11516`), add advisory
  `FORM_1099CAP_EXCHANGE_NOT_REPORTED` ("Form 1099-CAP from <corporation> shows $<box 2> received on <date>. If you had a gain, report
  the exchange as a Form 8949 sale on the Capital gain or loss screen (basis from your records); a loss is not allowed").
- **Test:** 1099-CAP for the taxpayer, box 1 2026-05-01, box 2 10,000, no rows, no 1099-B -> advisory present; add a typed row dated
  2026-05-01 proceeds 10,000 basis 6,000 -> advisory gone.
- **Owner decision needed:** no.

---

Not settled from the IRS texts: whether a 1099-B "Ordinary" gain that is not a contingent payment debt instrument (e.g. section 988)
belongs on Schedule 1 line 8z or as interest; the fix keeps line 8z for 1099-B. Pub. 550 / 1212 / 523 are not in the sources.
