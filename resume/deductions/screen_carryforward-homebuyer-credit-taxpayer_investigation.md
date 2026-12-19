# D.C. first-time homebuyer credit (carried over), Form 8859 (`carryforward-homebuyer-credit-taxpayer`) - read-only investigation (2026-12-19)

Sources: review page `taxpayer__carryforward-homebuyer-credit-taxpayer.md`; `us-tax-ui/src/app/forms/form-carryforward-homebuyer-credit.component.ts`
(231 lines), `data/dc-homebuyer-credit-help.ts` (61); `forms/form-prior-year-carryovers.component.ts` + `data/carryover-rows.ts:301` (signpost row);
backend `Form8859Rules.java`, `multireturn/MfsFormScoper.java` :1317-1366, `PriorYearCarryoverRows.java:83`; yaml `8859-carryforward-homebuyer-credit-*.yaml`.
IRS: **2026 Form 8859 (draft, with instructions on the form)** `docs/IRS-Forms/2026/f8859.pdf`. TurboTax static fdi7797, fdi10102661, fdi1813, fdi1814;
H&R Block `F8859KB.cxml`. Sidebar/heading already "D.C. first-time homebuyer credit (carried over)" (`screen-names.data.ts:184`).

Since the review: R33 (2026-12-12) - the import note now says the box stays empty and where the used amount shows (:68-71). The "Amounts carried
over from last year" signpost screen (S30, owner 2026-12-12) already lists this credit as a row linking here (`carryover-rows.ts:301`).

Spouse copy `carryforward-homebuyer-credit-spouse`: same component. `isMfs` (filing status = MFS) decides the wording: MFS -> her own carryforward;
otherwise "On a joint return there is one Form 8859 ..., on the Family Head's screen. Use this screen only if your spouse's own unused credit isn't in
the Family Head's amount." + gate "... that isn't in the Family Head's amount?" + `spousePriorYearCarryforwardContribution` (added to the joint line 1).

Context: TY2026 is the app's first filing year (owner 2026-12-03), so "last year's return done here" does not exist this season; the bridge
(Form 8859 line 4 -> line 1, `PriorYearCarryoverRows:83`) cannot fire for 2026 returns. The note promising it is therefore wrong for every user now.

## A. Possible defects

| # | Item | Verdict | Evidence |
|---|---|---|---|
| A1 | "Family Head" in user text (subtitle, gate, two help items) | REAL | help.ts subtitle, `spouseHasCarryforwardHomebuyerCreditInputs` and `spousePriorYearCarryforwardContribution` help; component gate :120. |
| A2 | **Spouse copy decides "separate" by `isMfs` only** - a married head-of-household couple living apart (two returns, R26j-re-4) gets the joint wording | REAL (new) | :111-113 and subtitle `dcHomebuyerSubtitle(spouse, isMfs)`; every sibling screen uses `householdReturns(...).separateReturns`. Compute scopes her leg through MfsFormScoper (:1362-1366), so the amount still lands on her own return - the words are wrong, the figure right (not traced for HOH-apart). |
| A3 | Joint wording shown when the status is neither joint nor separate (Single / HOH / not answered) | REAL | same `!mfs` branch; the PTC screen fixed the same bug (R159) with a "not a joint return" line. |
| A4 | Import note promises a bridge that cannot fire in 2026; value never shown | REAL | :68-71 (taxpayer only). TT shows the value: fdi1813 "We've transferred the amount of {value}. Make any necessary adjustments."; HRB "We have carried your $ ... carryforward from line 4 of your 2024 Form 8859 to line 1". |
| A5 | Two line numbers for one box ("line 4 of your 2025 Form 8859" label vs "(it goes on line 1 of this year's Form 8859)" in help) | NOT REAL (help says which is which) | label :123-125; help :52-53. Fine once the label leads with meaning. |
| A6 | Yes/no gate before a single amount | REAL (UX, S62) | an amount > 0 is the answer; compute reads `claimsCarryforwardHomebuyerCredit` (gate) - keep the column, set it from the amount. |
| A7 | Local CSS (unused `.radio-group`/`.radio-option`, 3-col row) | REAL (consistency) | styles :78-84. |
| A8 | Help header cites Form 8859 (2025) | REAL (comment only) | help.ts:2-4 (items cite 2026). |

Tax wording verified (2026 Form 8859): "You may claim only a carryforward of any unused credit (which is shown on your prior-year Form 8859, line 4)";
original credit smaller of $5,000 ($2,500 MFS) or price; line 3 -> Schedule 3 line 6h; Tax Liability Limit Worksheet with the Schedule 8812 Credit
Limit Worksheet B footnote; "carry forward ... until you have used all of it. You cannot carry the unused credit back". The help matches each.
"Bought before 2012": not on the IRS form; HRB says "expired for homes purchased after 2011" - usable in user text with that source (competitor, not IRS).

## B. Not-checked states (from code)
- Taxpayer: gate No -> amount cleared on save; Yes -> amount + note. Spouse MFS: own gate + amount, no note. Spouse non-MFS: contribution gate + amount.
- Field comparison: screen keys (`claimsCarryforwardHomebuyerCredit`, `priorYearForm8859Line4Carryforward`, spouse gate + contribution) = mapper keys =
  compute (`Form8859Rules`, MfsFormScoper remap). yaml not compared line by line (two fields; names match the yaml headings read).

## C. Owner questions

| Q | IRS | TurboTax | H&R Block | Verdict / recommendation |
|---|---|---|---|---|
| C1 Merge the small carryover forms into one "Carried over from earlier years" screen? | n/a | fdi7797 "Less Common Home Credits" groups MCC, homebuyer credit repayment and D.C. homebuyer as links; each topic keeps its own screens | own topic, one gate + amount | **Settled by a later owner rule: S30 (2026-12-12) - the "Amounts carried over from last year" page is a signpost that never takes an input another screen owns; it already links here.** Recommend: keep this screen as the owner, drop its own sidebar item unless relevant (C2), reach it from the signpost row. |
| C2 Hide the sidebar item unless last year shows a Form 8859 amount? | n/a | topic offered under "less common" (fdi10102661 "(This is not common.)") | "Most users will click No here." | **IRS SILENT; both competitors keep it under a less-common list** -> list it only when the signpost row is relevant or the user opens it; NEEDS OWNER (sidebar). |
| C3 Should the last-year upload read Form 8859? | n/a | own prior-year file only | own prior-year file only | **OPEN; recommend No** (rare; the upload only detects attached forms - extend the detection to Form 8859 so the signpost row says "Your 2025 return has a Form 8859", no line reading). |
| C4 (new) Joint return: spouse's own line 4 | One Form 8859 per return; a spouse's own 2025 line 4 exists only if the 2025 returns were separate. | not found | "Do YouOrSp have an unused credit ...?" - one question for the couple | **IRS: one form per joint return** -> on the Family Head's screen ask "your 2025 line 4" and, on a joint return, "your spouse's, only if you filed separate 2025 returns"; drop the joint spouse copy (sidebar - NEEDS OWNER). |

## D. Build list

| Item | Decision |
|---|---|
| One amount, no gate: "Credit left over from 2025" + muted "last year's Form 8859, line 4"; the gate column set from the amount (A6) | DO |
| Subtitle one sentence: "Only for people who bought a first home in Washington, D.C. before 2012 and still have part of that credit left." | DO |
| Replace the import note with the shown value when a bridge fills it; drop it while no prior return exists (A4) | DO |
| Spouse copy: `householdReturns().separateReturns` instead of `isMfs`; a "not a joint return" line for other statuses; no "Family Head" (A1-A3) | DO |
| Joint return: spouse's amount on the Family Head's screen, spouse item hidden (C4) | NEEDS OWNER (sidebar) |
| Sidebar: only when relevant; reachable from "Amounts carried over from last year" (C1, C2) | NEEDS OWNER (sidebar) |
| Result after compute: "Used this year: $X; left for 2027: $Y" (TT fdi1814) | DO |
| CSS / comment drift (A7, A8) | DO |
| Standard: an amount-only item needs no yes/no gate; imported values shown with source | suggest |

Pinned today: e2e `dc-homebuyer-credit-screen.spec.ts`, `line8859-carryforward-homebuyer-credit.spec.ts`, `form8859-joint-to-separate.spec.ts`,
`mfs-spouse-carryforward-homebuyer-credit.spec.ts`, `wired-form-previews-render.spec.ts`; Karma `form-carryforward-homebuyer-credit.component.spec.ts`
(:53 spouse copy).

## E. Not verified
Nothing run. Compute for a married-HOH-apart spouse leg (A2) not traced to the end. yaml read only by its field names.
