# lines_2026 — what the IRS requires, line by line

One file per Form 1040 **income-section** line (1a … 11a) and, under `forms/`, one file per schedule or form that
feeds those lines. Each file answers one question: **what does the IRS say must go on this line, and how is it figured?**

These files describe the **2026 IRS rules**, not the app. How the app implements each rule is in
`C:\us-tax\knowledge_2026\` (same file name), and the picture of the computation is in `C:\us-tax\flowcharts_2026\`.

## Sources

Every rule cites the IRS document it comes from: a file in `C:/us-tax/docs/books/2026/` and its page, for example
`docs/books/2026/i1040gi.pdf p. 23` (page = the PDF page number, which is what a PDF viewer jumps to; it can differ
from the number printed at the foot of the page). The 2026 editions are in `C:/us-tax/docs/books/2026/` (instructions) and
`C:/us-tax/docs/IRS-Forms/2026/` (forms); their `_status-*.csv` files say which are IRS final, which are IRS drafts and
which are still the 2025 edition. When the IRS has no 2026 edition yet, the 2025 one is cited and the file says so. Nothing
is taken from memory or general web pages.

## Layout of every line file

1. **At a glance** — one short paragraph and the formula.
2. **The IRS wording** — the line's text on the 2026 form, and the key sentences from the instructions (quoted, with page).
3. **What goes on this line** — every kind of amount that belongs here.
4. **What does not go here** — look-alike amounts, and the line or form where each one goes instead.
5. **Where the numbers come from** — table: source document / form, box or line, and how it enters.
6. **How to figure it, step by step** — numbered steps in plain language, including worksheets.
7. **Special cases and elections** — each with its rule and its source.
8. **Married filing jointly / separately** — whose amounts count, and any per-person limits.
9. **Forms to attach or keep** — what is filed with the return and when; what is only kept with records.
10. **Where the amount goes next** — the lines and forms that use this line.
11. **Worked example** — fictional people and numbers, every step shown.
12. **2026 amounts used** — thresholds, limits and rates, each with its source.
13. **IRS sources** — every document and page used.

Lines that are only a checkbox (3c, 4c, 5c, 6c, 6d, 7b) use the same layout with the sections that apply.

## Writing rules

- Plain language first; the formula and the IRS quotation back it up.
- Name a line as `Form 1040 line 1a`, `Schedule 1 line 8z`, `Form 8949 Part I` — never a bare number.
- Every dollar amount, threshold and date carries a source.
- Examples use fictional people, SSNs of the `000-00-0000` style and round numbers.

## Relation to the 2025 folder

This folder replaces `C:/us-tax/lines/` (tax year 2025) for tax year 2026 - the app files 2026 returns only. It is rebuilt
line by line in Form 1040 order (owner request 2026-12-06) from the 2026 IRS forms and instructions and the code as it is
now; discrepancies found on the way are fixed in the code or recorded in `C:/us-tax/outstanding.md`. Progress:
`C:/us-tax/lines_2026/_progress.md`.
