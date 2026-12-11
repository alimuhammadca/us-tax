# Brief: form-by-form UX/UI analysis of user input forms (2026-12-11) - ANALYSIS ONLY

Read `C:/us-tax/ux-research/review-2026-12/_brief.md` (owner's direction, rules) and `forms/_standard.md` (the target
standard every recommendation must move toward) first. **No code changes: do not edit anything under us-tax-ui, us-tax-be or
yamls; no builds, no browser, no servers, no commits.** You only write files under `C:/us-tax/ux-research/review-2026-12/forms/`.

"User input forms" = every screen that is not a statement and not a tax return form. You are given a list of forms. For EACH
form produce one JSON file `forms/json/<tab>__<form_id>.json` following the schema below exactly (UTF-8, valid JSON - validate
with `python -c "import json,sys;json.load(open(sys.argv[1],encoding='utf-8'))" <file>`; use `PYTHONIOENCODING=utf-8`).

## Material for each form
- Assignment list with screenshot paths: `data/input_forms.json` (tab, form_id, section, label, files default/expanded).
- The component: find it from the form id in `C:/us-tax/us-tax-ui/src/app/shell/shell.component.ts` (sidebar + routing) and
  read the WHOLE template and the field lists in its TypeScript (`C:/us-tax/us-tax-ui/src/app/forms/`), its help texts (help
  modal content / help files), its local styles, and the intake spec in `C:/us-tax/yamls/` when one exists.
- Screenshots: `screens/<area>/<form_id>.default.png` and `.expanded.png` (expanded = every gate answered Yes). Tall images
  are downscaled when read: slice into about 1440x1400 tiles (Python + Pillow; tiles under `tiles/forms/<your-batch>/`) and
  LOOK at them - layout findings must come from what is rendered. Measurements: `data/metrics/<form_id>.<state>.json`.
- Earlier findings to build on, not repeat blindly: `findings/*.md` (incomes, deductions, personal, visual_*, language,
  issues_and_overrides, field_names) and `data/text_inventory.csv`, `data/lang_*.csv`.
- The spouse tab usually has a copy of the form (`<form_id>-spouse` or similar, `screens/spouse/`): note it in `spouse_copy`
  with the differences that matter; do not write a separate file for it.

## What to analyse per form (owner's questions, plus more)
1. Layout: opportunities to improve the page (first window, column use, widths, alignment, gaps, boxes) - from the screenshot.
2. Language: labels, notes, help - plain rewrites.
3. Sections: grouping, titles, hierarchy, layout of sections.
4. Flow: order of sections and of questions inside them.
5. Input speed: what a typical user types and clicks today vs what they would need to; prefill, defaults, keyboard.
6. Gradual reveal: how the form should open and what appears when.
7. Relevance: which sections/questions are irrelevant for whom, and the rule that should hide each (name the fact and where
   the app already has it).
8. Consistency with the standard (cite S-rules) and with sibling forms.
9. More: repeated rows; totals and feedback; errors and validation; statement-derived values; duplicates of questions on other
   forms; person wording (you / spouse / child); empty state; destructive actions; accessibility (labels, contrast, keyboard,
   focus); field names that leak to the user; whether the form should be split, merged, renamed or moved in the sidebar;
   anything that looks like a defect.

## JSON schema (all keys required; use [] or "" when nothing)
{
 "tab": "taxpayer|dependent", "form_id": "", "sidebar_section": "", "sidebar_label": "", "component_file": "path:line",
 "spouse_copy": {"exists": true, "form_id": "", "differences": ""},
 "purpose_plain": "one sentence a non-expert would understand: what this form is for",
 "who_needs_it": "who should see this form at all, and roughly how common (common / occasional / rare / very rare)",
 "today": {
   "summary": "3-5 sentences: what the user meets, as rendered",
   "sections": [{"title": "", "gate": "the question/condition that opens it, or 'always'", "questions": 0, "remark": ""}],
   "counts": {"sections": 0, "questions_default": 0, "questions_all_open": 0, "help_icons": 0, "notes": 0,
              "words_all_open": 0, "height_default_px": 0, "height_expanded_px": 0, "first_question_y_px": 0}
 },
 "scores": {"layout": 0, "language": 0, "sections": 0, "flow": 0, "speed": 0, "relevance": 0, "consistency": 0},
 "score_reasons": {"layout": "", "language": "", "sections": "", "flow": "", "speed": "", "relevance": "", "consistency": ""},
 "findings": [{"area": "layout|language|sections|flow|speed|reveal|relevance|consistency|validation|prefill|accessibility|defect|other",
               "issue": "what the user sees, concrete, quoting text", "evidence": "screenshot file / file:line / measured number",
               "recommendation": "what to do, one or two sentences, no code", "standard": "S-rule ids or ''",
               "severity": "High|Medium|Low", "effort": "S|M|L"}],
 "label_rewrites": [{"current": "", "proposed": "", "why": ""}],
 "note_help_rewrites": [{"current": "first 200 chars...", "action": "keep|shorten|cut|move to help|merge", "proposed": ""}],
 "proposed_name": {"sidebar": "", "page_title": "", "one_line_purpose": ""},
 "proposed_structure": [{"step": 1, "section": "", "shown_when": "", "questions": ["plain wording of each question, in order"], "notes": ""}],
 "hide_rules": [{"what": "section or question", "hide_when": "", "fact_source": "where the app already knows it"}],
 "ask_once": [{"question": "", "also_asked_on": "", "recommended_owner": ""}],
 "prefill": [{"field": "", "from": "", "how_shown": ""}],
 "speed": {"typical_user": "who", "today": "fields typed / clicks / screens scrolled (estimate)", "after": "same, after the proposal (estimate)", "biggest_saving": ""},
 "placement": "stay | move to <section> | merge with <form> | split into <...> - with a one-line reason",
 "quick_wins": [""], "bigger_changes": [""], "open_questions_for_owner": [""], "possible_defects": [""],
 "standard_suggestions": [""], "tax_wording_cautions": [""], "not_checked": [""]
}
Scores are 1 (poor) to 5 (good) against the standard; be calibrated, not generous. `label_rewrites`: the 5-15 that matter most.
`proposed_structure` is the redesigned form in outline - the most important part: make it complete and concrete, with the
gradual reveal built in. Proposed wording must keep the tax meaning (IRS text decides); list doubts in `tax_wording_cautions`.
Estimates must be labelled as estimates. Say "from code, not seen" where you did not look at a screenshot.

When all your forms are done, also write `forms/batch_<your-batch>_notes.md`: cross-form patterns in your batch, forms that
should be merged/split/moved, suggestions for the standard, and what you did not check. Final message: short - files written,
the 5 forms with the lowest scores, and anything you could not do.
