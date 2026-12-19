# Mortgage credit certificate credit, Form 8396 (`mortgage-interest-credit-taxpayer`) - read-only investigation (2026-12-19)

Sources: review page `taxpayer__mortgage-interest-credit-taxpayer.md`; `us-tax-ui/src/app/forms/form-mortgage-interest-credit.component.ts` (507 lines),
`data/mortgage-interest-credit-help.ts`; backend `TaxReturnComputeService` ~36100-36290 (computeForm8396, `form8396Line3ForScheduleA`),
`ScheduleAComputations.java` :391-395 (Schedule A reduction), `Form8396Rules`, `personal/MortgageInterestCreditMapper.java`; yaml `8396-mortgage-interest-credit-*.yaml`.
IRS: **2026 Form 8396 with its instructions** `docs/IRS-Forms/2026/f8396.pdf`; Pub. 530 (on file, edition not checked). TurboTax static fdi1386,
fdi1387, fdi8468, fdi10102624-10102626; H&R Block `F8396KB.cxml`. Sidebar/heading already "Mortgage credit certificate credit" / Form 8396
(`screen-names.data.ts:182`, component :58) - the review's rename is done.

Since the review: N-32 (3) / O6 (2026-12-13) - the carryforward section shows also when no credit is allowed for this year's interest (:210-213).

Spouse copy `mortgage-interest-credit-spouse`: joint -> one yes/no "Did your spouse pay interest on the certified mortgage that isn't in the Family
Head's amount?" + one amount (`spouseMortgageInterestPaidContribution`, added to line 1 by compute); two returns -> full copy, gate "Does your spouse
claim a mortgage interest credit (a certificate in their name, or a credit carried forward) on their separate return?".

Interaction with the Schedule A rebuild (branch screen-dd1, not covered here): (1) line 1 falls back to `standard-deductions-taxpayer.homeMortgageInterestPaid`
(UI :405-407, compute :36126 / :36249) - if dd1 renames, splits (main home / second home / Form 1098 vs typed) or moves that field, both readers break
silently; (2) the credit's line 3 comes off Schedule A home mortgage interest (`__form8396Line3ScheduleAReduction`, ScheduleAComputations :391-395);
(3) the "Deductions" link target (:140-143).

## A. Possible defects

| # | Item | Verdict | Evidence |
|---|---|---|---|
| A1 | Name invites every mortgage payer | ALREADY FIXED | renamed "Mortgage credit certificate credit". |
| A2 | Carryforward hidden behind certificate eligibility | PARTLY FIXED | now shown on `showCore` even when not eligible (:210-213). Still one gate for two facts ("certificate ... or a credit carried forward", :335): a carryforward-only filer gets the three certificate questions and, leaving them blank, the whole certificate / interest / other-certificates sections (`notEligible` is false on blanks). |
| A3 | Third eligibility question reversed polarity (Yes = no credit) | REAL | :83-84 "Was the mortgage interest paid to a related person?" after two Yes-qualifies questions. |
| A4 | "Family Head" three times on the joint spouse copy | REAL | gate :337, amount label :71-72, subtitle (help). |
| A5 | Carryforward labels / line order 16, 14, 17 | NOT REAL | 2026 Form 8396 line 4 "2023 credit carryforward from line 16 of your 2025 Form 8396", line 5 "2024 ... line 14", line 6 "2025 ... line 17" - matches :218-220. Label wording still form-first ("2023 credit (line 16 of the 2025 Form 8396)"). |
| A6 | Fallback amount printed without $ | ALREADY FIXED | :139 `'$' + (deductionsInterest | number)`. |
| A7 | Line 1 fallback takes ALL home mortgage interest from the deductions screen | REAL (risk) | Form 8396 line 1: "Enter the interest you paid during the year on the loan amount (certified indebtedness amount) shown on your MCC. In most cases, this will be the amount in box 1 on Form 1098". The fallback (`homeMortgageInterestPaid`) can include a second home or a home-equity loan. Example: certified loan interest $8,000 + HELOC $1,500 entered as $9,500 on deductions, rate 20%, loan-amount boxes blank -> credit $1,900 instead of $1,600, and Schedule A cut by $1,900. Better source: the Form 1098 for this loan (TT/HRB link the 1098: HRB "Did you receive a Form 1098 that is associated with this interest?"). Depends on the dd1 field model. |
| A8 | Rate error as an amber section note, not at the field | REAL (S23) | :117-119. |
| A9 | Rare items open in the eligible state (reissue, own computation, co-owner share, other certificates with a 60-word note) | REAL (UX) | :121-190. |
| A10 | "(line 1)", "(line 2)", "(lines 4-6)" in titles/labels; "Name of the issuer" | REAL (wording) | :97-116, :132, :209. |
| A11 | No result line; Schedule A reduction not said in the eligible state | REAL | compute writes a note (:36208-36209) but the screen never shows the outcome. |
| A12 | "Other certificates" row card has Remove but no Clear; header help icon | REAL (small, S12) | :156-163. |
| A13 | Local CSS (3-col `mic-row`, `span-2`, row-card) | REAL (consistency) | styles. |

Tax wording verified (2026 Form 8396): qualified MCC from a state or local governmental unit; FHA / VA / Farmers Home / Homestead Staff Exemption
certificates don't qualify (help must keep this); main home in the issuer's jurisdiction; related-person interest -> no credit; rate 10%-50%;
over 20% -> $2,000 cap, prorated among non-spouse co-owners, and "no amount over the $2,000 limit ... may be carried forward"; reduce Schedule A
interest by line 3 "even if part of the line 3 amount is carried forward" (HRB help says the same); carryforward 3 years.

## B. Not-checked states (from code)
- Eligible: certificate (issuer, number, issue date with a 12/31 max, home address, rate), reissue yes/no -> date, new rate, interest after reissue
  (the interest box relabels "Interest paid before the reissue (old rate)"); interest section (interest, certificate loan, whole loan, own computed
  covered interest, co-owner share); other certificates (cards: number, rate, interest, two loan amounts); carryforward.
- Not eligible: amber reason + "A credit carried forward from earlier years can still be used - enter it below." and the carryforward section.
- Field comparison: screen keys = mapper keys (+ spouse gate and contribution); yaml lists the same names (+ `homeMortgageInterestPaid` as the import).
  No mismatch found.

## C. Owner questions

| Q | IRS | TurboTax | H&R Block | Verdict / recommendation |
|---|---|---|---|---|
| C1 Carryforward without a current certificate? | Form 8396 Part I lines 4-6 add 2023-2025 carryforwards to line 3 independently; the eligibility rules ("Who Can Claim") are about the certificate and this year's interest. | separate questions: fdi1386 "Do you have a Mortgage Credit Certificate?" and fdi10102624 "Do you have a prior year carryover of the mortgage interest credit?" | carryover boxes on the same entry screen | **SETTLED BY IRS TEXT: yes** (app already allows it, N-32). Recommend TT's split: two opening questions, each opening only its own part. |
| C2 Hide when no home mortgage interest is on file? | n/a | listed under credits, "(This is not common.)" | credits list | **OPEN (sidebar)**. Recommend: list when mortgage interest exists or a carryforward came from last year; otherwise under "less common" - the S37 situation `mortgage-property-tax` already lists it (`screen-relevance.ts:129`). |
| C3 Merge the three eligibility questions into one confirmation? | the three conditions are the Form 8396 "Who Can Claim" rules - all must hold. | not asked (help only) | HRB shows "Unfortunately, you can't claim ..." after its checks | **IRS SILENT on how to ask; TT asks none** -> one confirmation ("All of these are true: ... ") with "Which one isn't?" on No. Saved columns stay (set together). |
| C4 Put "MCC" in the name? | IRS title "Mortgage Interest Credit" | "Mortgage Credit Certificate" (fdi1386 title) | "Mortgage Interest Credit" | Already done ("Mortgage credit certificate credit", form number on line 2). Optional: add "(MCC)". |

## D. Build list

| Item | Decision |
|---|---|
| Two opening questions: certificate? / unused credit from earlier years? (A2, C1) | DO - the existing gate column can stay as "either is Yes"; if a second saved answer is wanted -> NEEDS OWNER (new field) |
| One eligibility confirmation (A3, C3) | DO |
| Line 1 from the Form 1098 of this loan (pick it), deductions-screen total only as a last resort with a warning (A7) | ADAPT (after dd1 lands; field names from dd1) |
| "Does the certificate cover the whole loan?" -> the two loan amounts only on No | DO (no saved field: blank amounts = whole loan, as compute reads today - check) |
| Carryforward labels "Unused credit from 2023 / 2024 / 2025" + muted source line (A5) | DO |
| Less common group: reissue, own computation, co-owner share, other certificates, different address (A9) | DO |
| Rate error at the field (A8); help icons on all fields (A12) | DO |
| Result line: credit, cap, Schedule A reduced by $X, carried to 2027 (A11) - TT/HRB show a summary | DO |
| Joint spouse copy folded into the main screen ("Interest your spouse paid on this loan that is not already included") (A4) | NEEDS OWNER (sidebar) |
| Copy certificate details forward each year (S29) | DO when a prior return exists (not this season - TY2026 is the first year) |
| Local CSS (A13) | DO |
| Standard: polarity rule; facts that don't change are copied forward; a credit that changes another figure says so | suggest |

Pinned today: e2e `mortgage-interest-credit-screen.spec.ts`, `line8396-mortgage-interest-credit.spec.ts`, `form8396-more-than-one-certificate.spec.ts`,
`form8396-reissued-certificate.spec.ts`, `form8828-mcc-home-sold.spec.ts`, `mfs-spouse-mortgage-interest-credit.spec.ts`, `figure-fixes-n32-a.spec.ts`;
Karma `form-mortgage-interest-credit.component.spec.ts`.

## E. Not verified
Nothing run. Whether the deductions field `homeMortgageInterestPaid` includes Form 1098 statement interest and other homes (decides A7's size) not
traced - depends on screen-dd1. Help file not read in full. Pub. 530 allocation example not re-read.
