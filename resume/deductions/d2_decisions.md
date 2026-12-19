# D2 build decisions (2026-12-19; parked items are outstanding.md N-88 - do NOT build those unless answered)

Work lists: resume/deductions/screen_{form-8283,investment-interest-expense-deduction,qbi-deduction-taxpayer,passive-activity-carryforward-taxpayer}_investigation.md.
Build on top of main AFTER screen-dd1 is merged (Schedule A changed: line 8b, About you questions). Build every REAL defect and DO item, plus:

## Form 8283 (noncash charity)
- "Various" acquisition date = held more than one year when the user says so / per i8283 (fix Form8283Deduction; example coin
  collection cost $1,000 value $3,000 -> $3,000 if long-term); help "smaller of cost or value"; "Given by" only on a separate-return
  case where something reads it. Q1 (only place for noncash gifts, delete 9 fields): PARKED N-88 1. Q2: skip (keep per-gift card).
## Form 4952 (investment interest)
- Joint return: the spouse's Forms 1099-INT / 1099-DIV count in line 4a whichever copy answered Yes; blank line 4a includes Form
  1099-OID and Interest income screen amounts; "line 4a missing" false alarm; line 4d auto-fill explained; line 5 help years
  (2026 text); imported carryover shown read-only.
- Q1 election: show a hint (maximum useful amount) only, never prefill. Q2 income lines read-only: DO. Q3 one screen per joint
  return: PARKED N-88 2.
## QBI deduction (Forms 8995 / 8995-A)
- A1 (Statement A wages / UBIA / SSTB dropped when QBI box blank) - fix with the hand-worked example ($20,000); A2 help keys; the
  carryforward question wired or removed from the screen if compute never needs it (no field delete - report); less common boxes
  only when relevant; business loss typeable; patron message names the current screen; K-1 without EIN gets a card; yaml text.
- Q1 hide wages / UBIA / SSTB when clearly below the threshold (with a margin; compute still checks): DO. Q2 one-sentence empty
  state: DO. Q3 show last year's imported carryforward with a change option: DO (no new field). Q4 pick list for aggregation groups
  saving into the same groupLabel: DO.
## Form 8582 (suspended passive losses)
- A1 a final K-1 with a blank participation answer gets the disposition question; A2 at-risk wording covers businesses you run;
  box 2 rental question only when relevant; Add buttons only with something to pick; spouse "your" label.
- Q2 show last year's carried losses and basis (endpoint addition, no saved field): DO. Q4 one card per K-1 with the same saved
  keys: DO. Q5 keep the SE question under Less common.
- Q1 hide without a K-1 + listing changes (drop rental-only situations, add Form 1041 K-1), Q3 active participation per K-1 (new
  field), Q6 rename (sidebar) / A3: PARKED N-88 3-5.

Migration: V803 only if unavoidable.
