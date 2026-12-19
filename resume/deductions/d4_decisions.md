# D4 build decisions (2026-12-19; IRS text / competitors; parked items are outstanding.md N-86 - do NOT build those unless answered)

Work lists: resume/deductions/screen_{premium-tax-credit,foreign-tax-credit,prior-min-tax-credit,mortgage-interest-credit,carryforward-homebuyer-credit}-taxpayer_investigation.md.
Build every REAL defect and DO item in their build lists, plus:
- All five: notes that promise "filled from last year's return" must not promise it - 2026 is the first year returns are filed
  here; say "type it from your 2025 Form ..." and keep the bridge code (it fires next year).

## Form 8962
- Part V (year of marriage) only on a joint return - screen AND compute (2026 i8962 Table 4).
- A Form 1095-A on file with advance payments: no gate question, the credit is claimed (compute already forces it); otherwise ask.
  Fix the No-vs-1095-A conflict; fix the dependents note; spouse duplicate text; yaml text in report.
- Marriage: ask "married in 2026? -> month" on this screen when Part V applies (no new field if a home exists; else report).
- Immigration question delete and one-percentage box: PARKED (N-86 1, 2).
## Form 1116
- Garbled spouse note; credit-or-deduction only when there is foreign tax; AMT history question only when AMT applies; Schedule K-3
  counts as a qualified payee statement for the no-Form-1116 election (trace compute; fix if it blocks); accrual warning before the
  choice; ask only the currency that applies (paid vs accrued).
- Assume "paid", accrual under "Less common" (TurboTax). One plain question for the 16-day / legally owed conditions (H&R Block).
- Election default: PARKED (N-86 3) - leave as is.
## Form 8801
- Over-credit: lines 1+2e and 2 required when lines 10/11 are typed (or the credit treated as 0 with a message saying where to go).
  Example: $3,000 AMT from state tax only -> $0 credit.
- Labels name the 2025 Form 6251 / worksheet lines the user copies from; ask only line 4 and 5 when the 2025 return used the
  qualified-dividends worksheet (no new saved field - infer from which boxes are filled, or ask without saving; if impossible,
  report); lines 1b / 2e as two boxes summed into the existing field (use compute's fallback if it has a home).
## Form 8396
- Split the gate that covers two facts; related-person question polarity (Yes = qualifies); "Family Head" wording; result line
  (credit and the Schedule A reduction).
- Line 1 fallback risk: ask "Does this certificate cover the whole loan?" (no new saved field if possible) and never fall back to
  ALL home mortgage interest silently; coordinate the reader of standard-deductions homeMortgageInterestPaid - branch screen-dd1
  is changing Schedule A (adds a line 8b box, keeps 8a); do not rename that field.
- Three eligibility questions -> one confirmation (TurboTax asks none).
## Form 8859
- Separate-return test like the sibling screens (MFS or married living apart / HOH); joint wording only on a joint return;
  "Family Head" wording; gate in front of a single amount removed (amount blank = none).

Sidebar changes and new fields: PARKED (N-86). Migration: V802 only if unavoidable.
