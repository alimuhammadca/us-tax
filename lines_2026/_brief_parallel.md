# Brief for a PARALLEL analysis step of the 2026 documentation rebuild

Owner 2026-12-07: speed up with several agents at once. Several analysis agents now run at the same time, so code changes
and tests are NOT done by you - they are done afterwards, one at a time, by a single fixer. Your job is the documents and a
precise findings file.

Read `C:/us-tax/lines_2026/_brief.md` for the goal, the sources, the file layouts and the writing rules - all of that still
applies - EXCEPT the parts about fixing, tests and commits, which this brief replaces:

## What you do

1. Write your line's files (and the forms/ and mappings files your assignment lists) exactly as `_brief.md` describes, from
   the 2026 IRS texts and the code as it is now (read-only).
2. In the knowledge file section 8, every difference between the code and the 2026 IRS text is a row with an id
   `D26-<line>-<n>` (or `D26-<form>-<n>`) and status **"Deviation - fix pending"** (or "Not supported" / "Owner decision").
3. Write `C:/us-tax/lines_2026/_findings/<your-step-name>.md` with one section per finding:
   - id, one-line summary, severity (wrong tax amount / wrong form display / text only)
   - the IRS source (file, PDF page, quoted sentence)
   - the code location (`file:line`) and what it does now
   - a concrete proposed fix (which method, what change) and a test that would pin it (inputs -> expected value)
   - `owner decision needed: yes/no` - yes when the fix adds or deletes a field on a statement, tax-return form preview or
     personal form, or changes a form's structure; then also write the yes/no question for the owner
   Be specific enough that another agent can make the fix without re-reading everything.

## What you must NOT do (other agents are working at the same time)

- Do not edit any code (us-tax-be, us-tax-ui), and do not run Maven, npm, ng or Playwright.
- Do not edit `outstanding.md`, `history.md`, `rules.md`, `_progress.md`, or any file outside your assignment. Do not edit
  mapping or forms/ files assigned to another step (read them if they exist).
- Do not run git (no add / commit / push) - the coordinator commits your files.
- Do not start or stop servers.

## Report back (short)

Files written; findings (id + one line each, flag owner decisions); anything you could not settle from the IRS texts.

## Lines 11b-38 (rows 32-38, added 2026-12-07)

The 2025 template files for lines 11b-38 were removed from disk in the owner's reorganisation but are still in git. Read them
read-only with `git -C C:/us-tax show HEAD:lines/<name>.md` (also `HEAD:knowledge/...`, `HEAD:flowcharts/...`; list with
`git -C C:/us-tax ls-tree --name-only HEAD lines/`). This read-only `git show` / `git ls-tree` is the only git you may run.
Names there: 11ab, 12abcde, 13ab, 14-38, 25abcd, 27abc, s8812, 8615, 8962, 2210, 1116, knowledge/line-28-actc-schedule-8812.
Note the 2026 Form 1040 renumbers: new line 12f (non-itemizer charitable deduction), 13a = Schedule 1-A line 44, 13b = QBI
(Form 8995 / 8995-A), 14 = 12e + 12f + 13a + 13b, new 24b (Form 1062 line 15) / 24c, new 32b (Schedule 3-A) / 32c.
Name the files for a multi-line step by line (e.g. `12a.md` ... `12e.md`, or one combined `12abcde.md` if the 2025 template
combined them - say which in the findings file).
