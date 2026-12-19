# D5 build decisions (2026-12-19; parked items are outstanding.md N-89 - do NOT build those unless answered)

Work lists: resume/deductions/screen_{energy-credit,clean-car-credit,alt-fuel-credit,electric-vehicle-credit}-taxpayer_investigation.md.
2026 facts (IRS texts on disk, drafts for 5695 / 8936): Form 5695 only carries the 2025 line 16 carryforward; Form 8936 only for a
vehicle acquired (written contract + payment) by 9/30/2025 and placed in service in 2026; Form 8911 for property placed in service
1/1-6/30/2026; Form 8834 unchanged (Schedule 3 line 6i). 2026 is the first filing year here: notes must not promise "brought in
from last year" - say "type it from your 2025 form"; keep bridge code.

## Form 5695: fix every REAL defect; on a joint return one box for both spouses (one Form 5695, line 1) - the spouse copy becomes a
pointer to the Family Head's screen (keep saved fields; drop the dead "different main home" question from the screen only).
Rename + ~60 dead column deletes: PARKED N-89 1, 2.
## Form 8936: blank contract date with a 2026 delivery -> a stop that says where to go (required mark stays until the contract date
is typed; compute never falls back silently); commercial vehicles: no $7,500 default for 2026 (IRS draft), option only with a
business; spouse joint gate wording follows the cutoff; married-living-apart / HOH split wording + income section; old "Standard
deduction screen" note renamed; 2026 income test: 2025 income asked only when 2026 is over the limit, add-back box hidden (no field
delete). Spouse copy on a joint return: PARKED N-89 3.
## Form 8911: the decided stop for a blank placed-in-service date (N-36 (6)) - build it; gate mentions the June 30, 2026 cutoff; output
model date line = 5; census tract help with the IRS steps and the two links; Form 6251 trigger reads the right key on the spouse copy;
address first, coordinates under "Less common".
## Form 8834: spouse-only claim on a joint return gives the credit (computeForm8834 / Form8834Release must not require the Family
Head's gate); Form 6251 trigger key; say on screen that the typed Form 8582-CR allowed amount wins (line 1). Listing move and the
carryover-page row: PARKED N-89 4.

Migration: V804 only if unavoidable.

## OWNER APPROVED 2026-12-19 - BUILD these too (override the PARKED lines above)
- N-89 1: sidebar name "Home clean energy credit (carried over)" (names.json + gen.py change in your report).
- N-89 2: DELETE the ~60 dead 2025 Part I / II columns of Form 5695 (entity, mapper, yaml text, column drops).
- N-89 3: Form 8936 (and Form 8911) on a joint return: both spouses' vehicles / equipment on the Family Head's screen; the spouse's
  item is a pointer (no new field).
- N-89 4: Form 8834 listed with the passive-loss carryover situation (not the car buyer one), plus a row on "Amounts carried over
  from last year".
Migration: V804.
