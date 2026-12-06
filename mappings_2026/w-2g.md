# Form W-2G (`w-2g`) - every box and where it goes

Tax year 2026. Paths are relative to `C:/us-tax`. `TRCS` = `us-tax-be/src/main/java/com/ustax/microservices/TaxReturnComputeService.java`;
`MS` = `us-tax-be/src/main/java/com/ustax/microservices/`; `MAP` = `MS/statement/W2gMapper.java`; `UI` = `us-tax-ui/src/app/forms/form-w-2g.component.ts`.
Line numbers as of 2026-12-06.

---

## 1. What this statement is

A casino, track, lottery or other payer gives Form W-2G, Certain Gambling Winnings, for winnings that meet the reporting threshold or had
tax withheld (`IRS-Forms/2026/fw2g.pdf p. 5`, Instructions to Winner): "Generally, report all gambling winnings under the 'Other income'
line of Schedule 1 (Form 1040). You can deduct 90% of your gambling losses as an itemized deduction, but the amount you deduct cannot be
more than the amount of your winnings." Schedule 1 line 8b (`books/2026/i1040gi.pdf p. 95`): "Beginning in 2026, your gambling loss
deduction on Schedule A will be limited to the lesser of (1) 90% of your gambling losses or (2) your gambling winnings ... Attach Form(s)
W-2G to Form 1040 or 1040-SR if any federal income tax was withheld."

- **Form revision:** Form W-2G (Rev. January 2026); Instructions for Forms W-2G and 5754 (Rev. January 2026) `books/2026/iw2g.pdf`.
  **New for 2026** (`iw2g.pdf p. 1`): "The minimum threshold amount for payments made in calendar year 2026 is $2,000" (indexed from now
  on); a new section on sports wagering; the per-game thresholds are now stated as "the applicable reporting threshold" (`p. 5`).

**Whose statement it is.** `winnerTIN` (`MS/ReturnStatementOwners.java:49`); name match (`MS/PersonNameMatch.java:37`). **Storage:** `MAP`
writes `se_w2g` (state rows boxes 13-18 in a child table); upload post-processing `MS/GenericFieldMapper.java:528-531`, `:7876-8260`.
Loaded `TRCS:3832`.

## 2. Box by box

| Box | IRS caption | App field | Where it goes on the return (IRS) | What the app does | Status |
|---|---|---|---|---|---|
| - | Payer name / address / TIN / telephone | `payerNameAddress`, `payerName`, ..., `payerTIN`, `payerTelephone` | Identification | Stored | Not used |
| - | Winner name / address / TIN | `winnerTIN`, `winnerFirstName`, `winnerLastName`, ..., `winnerZipCode` | Whose winnings | Person filter; line 8b per person (`MS/Schedule1StatementDefaults.java:65-90`) | Match |
| 1 | Reportable winnings | `reportableWinningsAmount` | Schedule 1 line 8b (`fw2g.pdf p. 5`; `i1040gi.pdf p. 95`) | Box 1 + box 7 fill line 8b; a typed total below that is replaced, advisory `OTHER_INCOME_LINE8B_BELOW_W2G_TOTAL` | Match |
| 2 | Date won | `dateWon` | Informational | Stored | Not used |
| 3 | Type of wager | `typeOfWager` | Informational | Stored | Not used |
| 4 | Federal income tax withheld | `federalIncomeTaxWithheldAmount` | Form 1040 line 25c (`i1040gi.pdf p. 42`) | Line 25c (`TRCS:8514`) | Match |
| 5, 6 | Transaction, race | `transaction`, `race` | Informational | Stored | Not used |
| 7 | Winnings from identical wagers | `identicalWagersWinningsAmount` | "additional winnings from identical wagers" (`iw2g.pdf p. 3`) - part of line 8b | Added to box 1 | Match |
| 8, 10 | Cashier, window | `cashier`, `window` | Informational | Stored | Not used |
| 11, 12 | First / second identification no. | `firstIdentificationNumber`, `secondIdentificationNumber` | Informational | Stored | Not used |
| 13-18 | State / local winnings and tax | state rows | State return; state / local tax on Schedule A line 5a | State withholding list (`TRCS:9351`) | Match |
| - | Winner's signature / date | `winnerSignature`, `winnerSignatureDate` | Returned to the payer | Stored | Not used |

## 3. Checkboxes and codes

None.

## 4. Questions the app asks with this statement

Other incomes screen: line 8b total (only when more than the W-2G total). Deductions: gambling losses (Schedule A line 17a, 90% then up to
the winnings - `MS/ScheduleAComputations.java:920-935`).

## 5. Differences from the IRS instructions

**D26-w2g-1 - the line 8b help gives the 2025 per-game thresholds and no 90% loss limit.** Deviation - fix pending (text only).
`us-tax-ui/src/app/data/other-incomes-help.ts:176-182` says "A Form W-2G comes for bingo and slot machines of $1,200 or more, keno of $1,500
or more, ... most other bets of $600 or more" and "Losses ... are an itemized deduction on Schedule A, up to the winnings". For 2026 the
minimum threshold is $2,000 (`iw2g.pdf p. 1`) and losses are limited to 90% (`fw2g.pdf p. 5`; `i1040gi.pdf p. 95`). The header comment
(`:14-16`) repeats the 2025 figures. The compute is right (W-2G amounts used as entered; 90% in Schedule A).

## 6. IRS sources

- `docs/IRS-Forms/2026/fw2g.pdf` p. 3, 5 (Rev. January 2026).
- `docs/books/2026/iw2g.pdf` p. 1, 3, 5 (Rev. January 2026).
- `docs/books/2026/i1040gi.pdf` p. 42 (line 25c), p. 95 (Schedule 1 line 8b).
