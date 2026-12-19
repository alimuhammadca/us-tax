# D3 build decisions (2026-12-19; IRS text / competitors; parked items are in outstanding.md N-85 4-8 - do NOT build those)

Work lists: resume/deductions/screen_{earned-income-credit,education-credits,savings-credit,elderly-disabled-credit}-taxpayer_investigation.md.
Build every REAL defect and every DO item in their build lists, plus:

## Earned income credit
- Q1 "Has the IRS ever reduced or denied your EIC?" in a closed block, blank = No: DO (both competitors).
- Q2 show the credit or the reason for none, from the last computed return: DO.
- Q3 typed child: ask "married at the end of 2026?" first; ask the joint-return question only after Yes. No age cut-off.
- Check the "younger than you" test (full birth date, not birth year) in the calculation as well as on screen.

## College tuition credits (Form 8863)
- Q1 the app chooses American opportunity vs lifetime learning per student, with an override: DO only if the override already has a
  saved home; if it needs a new saved field, build the automatic choice as a suggestion text only and report.
- Q2 Form 1098-T amounts as a visible suggestion the user confirms, never a silent copy: DO.
- Q3 one student list per joint return: PARKED (N-85 4) - not built.
- "Credit denied before" only for the American opportunity credit (2026 i8863 draft, Form 8862).
- No Yes on "entered every Form 1098-T" with none on file - say what to do instead.

## Retirement savings credit (Form 8880)
- Q1 after a compute and income over the limit: one sentence saying why, inputs closed; before any compute, the form shows.
- Q2 income limits from reference data (GET /api/reference-data), not hard-coded in UI or compute.
- Q3 2027 label: already fixed; close.  Q4 show the estimated credit from the last computed return: DO.
- `hasSavingsCredit`: parked for delete (N-85 5) - leave it.

## Credit for the elderly or disabled (Schedule R)
- Separate return + lived together: stop asking the rest after the "no credit" sentence (IRS bars the credit).
- Under 65 with no taxable disability income: give the verdict. Add the result line from the last computed return.
- Q1 / Q2 parked (N-85 6, 7): keep the "Do you want to claim" question as it is. `confirmQualificationSupportReady` parked (N-85 8).
- Help cites the 2026 instructions where on disk (else the newest, and say which).

Migrations: none expected; if unavoidable V801 only (V800 belongs to D1, V802+ to later batches).
Another builder (branch screen-dd1) is changing the Standard or itemized deductions screen, About you (can-be-claimed / blind moved
there) and the Schedule 1-A screen at the same time. Do not touch those screens; keep shared-file edits (shell, names, help index) small.
