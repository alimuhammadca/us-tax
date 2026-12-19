# D1 build decisions (2026-12-19, by IRS text / competitors; owner rule: research, then act; park only the rest)

Work lists: resume/deductions/screen_standard-deductions-taxpayer_investigation.md and
screen_additional-deductions-taxpayer_investigation.md. Build every REAL defect and every DO item in their build lists, plus:

## Standard or itemized deductions
1. Result band from the last calculation (standard vs itemized, the amounts): DO (both competitors; numbers only from the compute).
2. "Can someone else claim you" and "blind" move to the About you screen (Family Head and spouse), SAME saved keys, no new field
   (both competitors ask it in personal info; the defect - question unreachable in production - gives a wrong deduction). The
   standard-deduction screen no longer asks them. Make sure the production relevance rule cannot hide them again.
3. End the form after "None of these": DO, topics read from the "What happened in 2026" ticks (checklist section 29).
4. Medical 7.5% floor shown in dollars with "about", from the last calculation's AGI: DO.
5. Reverse mortgage: no age gate; put it in an "anything unusual about this loan" list.
6. Typed mortgage interest: "replace" per Form 1098 (not all Forms 1098). The Schedule A line 8b box (no Form 1098) is a NEW saved
   field -> NOT built; parked for the owner (N-85).
7. Investment-theft box: only when relevant; fix the casualty pointer contradiction.
8. Spouse "Does your spouse itemize?" on separate returns: verify MfsFormScoper:1334 and fix so the answer is used (IRS: if your
   spouse itemizes on a separate return you must itemize).
9. section250DeductionAmount dead field: do NOT delete (field delete needs owner) -> parked N-85.
10. Minor items (Family Head wording, gambling question length, 2026 instructions cites, keyboard help icons, Enter key): DO.
11. Intake yaml mismatch: give the exact yaml text in your report (I write it).

## Additional deductions (Schedule 1-A)
1. Overtime: when a W-2 for that person is on file, show the code TT amount per W-2 read-only and the calculation uses only code TT;
   the typed box only when no W-2 for that person is on file (2026 instructions, line 16).
2. Tips: pre-answer the tips and occupation questions from the W-2 (box 12 code TP + listed box 14b code) the way the dependent copy
   does, for Family Head and spouse; changeable; no new field.
3. VIN: hint only, never an automatic "assembled in the U.S." answer; Form 1098-VLI box 7 answers it where present.
4. Senior line: say nothing when under 65 (and hide the box).
5. Car-loan-only copies: a new sidebar NAME needs the owner -> parked N-85; the subtitle may already say it; fix the in-screen title only.
6. Form 1098-VLI vehicles shown on the screen as cards (N-84 item 5) with their two missing questions answerable there, and
   conditions-before-amounts order on each vehicle (N-84 item 5) - for the taxpayer, spouse AND dependent copies, no new field if the
   answers already have a home; if they need a new field, stop and report.
7. Hide the foreign-income note and the Schedule C / E / F boxes when not relevant; "you" not "the buyer"; overtime note shows code TT.
8. Outside the screen: the "I gave money to charity" tick text on "What happened in 2026" must mention the 2026 line 12f deduction
   ($1,000 / $2,000 joint) for people who don't itemize (text only).

Migrations: none expected. If one is unavoidable, use V800 only (V801+ belong to other batches).
