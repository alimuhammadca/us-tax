# CURRENT (2026-12-19): Deductions screens program - see resume/deductions_plan.md (batch table, briefs, report copies in resume/deductions/).

# Resume here (paused 2026-12-15 evening - owner out of credits)

State: all screens queued this week are merged and pushed to main (backend 8864a228+, UI 271802ed+). Nothing is deployed; the full
e2e regression has not been run (owner's call). Open decisions are recorded in outstanding.md N-38 (ay) / (az) and N-72..N-80.

In flight (NOT merged) - two builds of the owner's second review round (answers: resume/review2_answers.md):
- branch screen-rvd, worktrees C:/us-tax/us-tax-be-rvd + C:/us-tax/us-tax-ui-rvd, migration V790. Items: line 24f back to per-employer
  (26 U.S.C. 219(b)(3)(B) -> 415(c)(3)(A)), insolvency per person for business / farm debt, Other pay listing, PSO pick limited to its
  plan, line 24b beside 8l, dependent Pensions RMD waiver reason, old pension path removed, workplace-plan rollover answer split.
- branch screen-rve, worktrees C:/us-tax/us-tax-be-rve + C:/us-tax/us-tax-ui-rve, migration V791. Items: PFIC 1291TAX on cards,
  1099-MISC rents notice, SE optional-method both-ways comparison, CRP only with K-1 code AQ, reduced exclusion on a swapped home,
  owners on passive credit rows.
Each builder was told to commit (WIP allowed) and write done / half-done / not-started into its notes file
(scratchpad rvd_merge_notes.md / rve_merge_notes.md - the scratchpad is temporary; if gone, read `git log` on the two branches).

To resume:
1. `git -C C:/us-tax/us-tax-be log --oneline main..screen-rvd` (and rve, and the UI repo) to see what each branch holds.
2. Finish the unfinished items on each branch (brief: resume/screen_build_common_rules.md + the item list above), then merge each into
   main with the usual merge process (full backend + UI suites with surefire reports cleared, migration restart, the related e2e specs one
   at a time - two lanes: e2e/.env.lane2 is the second test account - look at the screen, notes, commit and push per screen).
3. Helper scripts used by the merge agent are copied here (e2e.sh, suites.sh, clmerge.py, tokmerge.py, listtail.py, docsutil.py) -
   their paths point at the old session's scratchpad; edit the S= line before using them.
4. Remove the two worktree pairs after merging (delete the UI node_modules JUNCTION first, never recursively).

## Status at pause (both builders stopped cleanly, nothing uncommitted)
- screen-rve: ALL 6 items built and committed (V791). Not yet run: guard tests, FlagWordsGuardTest, the full backend suite. Open
  questions in resume/rve_merge_notes.md (Q2: confirm the output column out_form_1040.tac_form8621_fund_taxes_json). Ready to merge.
- screen-rvd: items 1-4 DONE (line 24f per employer, insolvency per person, Other pay listing, PSO per plan). Item 7 HALF DONE (WIP
  commits be 75c47313f / ui fdfa2a2f; about 30 backend tests still fail - list in resume/rvd_merge_notes.md). Items 5 (line 24b beside
  8l), 6 (dependent RMD waiver reason) and 8 (workplace rollover split) NOT STARTED. V790 still free.
  Next: finish item 7 (or revert its two WIP commits and merge items 1-4 first), then build 5, 6, 8.
