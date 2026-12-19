# D6 build decisions (2026-12-19; parked items are outstanding.md N-92 - do NOT build those unless answered)

Work lists: resume/deductions/screen_{se-deductions-taxpayer,home-office-actual-taxpayer,form-8990}_investigation.md.

## Self-employed health insurance and retirement plans
- A1 S corporation branch must not skip Schedule 1 line 16 (example: SEP $7,000 on a Schedule C side business -> line 16 $7,000).
- A5 long-term care age limit per PERSON across all Forms 7206 on a joint return (example: spouse 55, $1,860 once, not $3,720).
- A3 / A4 (solo 401(k) legal maximum, age-50 catch-up): only with a figure from an IRS text ON DISK (2026 Form 7206 / i7206 draft,
  Pub 560 if present, Notice in docs) - if none on disk, do not invent a figure: add an advisory without a number and report it.
- Help: S corporation Form W-2 box 5 (2026 Form 7206 line 11), not box 1. Marketplace share box only with a self-employed spouse.
- Month grids: one Yes/No first, then one grid with "All year"; dependent grid only with a dependent; long-term care grid only with
  a long-term care premium. No new saved field.
- Keep it in Deductions; link to it from Business income. Spouse yaml text in the report.
## Home office (Form 8829) - taxpayer, spouse and dependent copies share the component
- Yes with no business: say where to go, no boxes; carryover asked once (per office); office area <= home area check (a stop that
  says what to change, not a silent 100% cap); carryover labels = last year's lines 43 and 44; office-only column mortgage interest
  shows a dash (IRS: never column (a)); help "you" -> the person on spouse / dependent copies; the dependent copy does not ask about
  the Standard or itemized deductions screen; name not in brackets in the title; CSS tidy; yaml text in the report.
- Gate hidden, saved answer kept and set from Business income (no field delete). "Add another home used for business" as a link.
## Form 8990
- A1: a typed Schedule A row without an EIN that matches a K-1 row (same partnership name, or ask the EIN when K-1 rows exist) is
  not counted twice (example: K-1 13K $10,000, 20AE $5,000 -> $5,000 deducted and carried accordingly); require the EIN on typed
  rows when any K-1 has box 13 code K.
- Show the K-1 rows read-only with a "change" link; line 7 not "still to answer" when worked out; lines 4 / 15 / 16 / 26 explain why
  they are hidden; gate rewritten as a short question; on a joint return a "one form for your joint return" note and return-level
  questions on the Family Head's copy only; yaml line 2; CSS / title.

Migration: V805 only if unavoidable. Sidebar / listing changes, new fields, deletes: PARKED (N-92).
