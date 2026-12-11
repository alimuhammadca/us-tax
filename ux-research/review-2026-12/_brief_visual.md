# Visual pass (phase 2) - read `_brief.md` first; same rules (analysis only, no app edits, no browser, no builds)

You review the UI as it actually renders, from captured material under `C:/us-tax/ux-research/review-2026-12/`:
- `screens/index.csv` (form id, sidebar section, label, kind, file, height, notes) and `screens/<area>/*.png` (1440x900 full-page;
  `default` and, for input screens, `expanded` = all gates answered Yes). Read `findings/capture_notes.md` for caveats first.
- `data/metrics/*.json` (measured per screen: headings, controls with widths/heights/left x/gaps, fonts, colours, radii, buttons),
  `data/metrics_summary.csv`, `data/consistency_outliers.md`, `data/overflow_1366.csv`.
Look at the PNGs with the Read tool. Tall pages are downscaled when read: for detail, slice them into tiles (Python + Pillow, script
and tiles in `C:/us-tax/ux-research/review-2026-12/tiles/<your-area>/`, about 1440x1400 px per tile) and read the tiles. Look at EVERY
screen in your area at least in its default state, and the expanded state of input screens.

What the owner asked for, literally: "The gaps between sections, questions, instructions and boxes. Shapes and sizes of the boxes and
their alignment." Plus consistency across screens. So, per screen and across screens, judge with numbers from the metrics:
- vertical rhythm: gap title->first section, section->section, section title->first question, question->question, label->control,
  control->hint/note, last question->button bar; uneven or cramped or wasteful gaps; nested boxes inside boxes;
- boxes: input widths vs expected content (a ZIP box as wide as an address box; money boxes of 5 different widths), heights, border
  colour/weight/radius, section-card styles, grey panels, radio/checkbox styles, select vs input mismatch;
- alignment: left edges of labels and controls (count distinct x positions), ragged columns, labels above vs beside, right-aligned
  money, baseline alignment of inline label+input rows, buttons that jump position between screens;
- typography: screen title / section title / sub-section / label / note sizes and weights - is the hierarchy visible at a glance?;
  line length of notes; text that wraps badly or is clipped;
- colour and contrast (estimate ratios from the colours in metrics), use of colour for meaning, link styles;
- density and scanning: how much of the first window is chrome vs content; where the eye lands; walls of text; empty space;
- states visible in the captures: required marks, errors, disabled, read-only/prefilled, empty states;
- anything broken: overlap, clipping, misplacement, inconsistent icons.
Also verify, where your area allows, the items other reviewers flagged "from code, not seen live" (listed in your task).
Write findings in the brief's format with the screenshot file name as evidence and measured numbers. Prefer patterns with screen lists
and counts, then 2-4 bullets per screen. End with: the dominant pattern in your area described precisely (so it can become the
standard), the 10 worst screens, top 10 issues, and what you did not look at. Final message short.
