# Brief for one step of the 2026 documentation rebuild

You are doing ONE step (one Form 1040 line) of a sequential rebuild. Only one step runs at a time; nothing else is editing
the code while you work. Read `C:/us-tax/lines_2026/_progress.md` first (the plan and what earlier steps did).

## Goal

For your line, write the 2026 versions of:

1. `C:/us-tax/lines_2026/<line>.md` - what the **2026 IRS** requires (layout: `C:/us-tax/lines_2026/README.md`).
2. `C:/us-tax/knowledge_2026/<line>.md` - how the **current code** does it, compared with the 2026 rules (layout:
   `C:/us-tax/knowledge_2026/README.md`). Read the code; cite `file:line`; never trust a comment over the code.
3. `C:/us-tax/flowcharts_2026/<line>.md` (Mermaid; layout `C:/us-tax/flowcharts_2026/README.md`), then generate the
   `.drawio` with `python C:/us-tax/flowcharts_2026/_tools/mermaid_to_drawio.py C:/us-tax/flowcharts_2026/<line>.md`.
4. The `forms/` files (in all three folders) and `mappings_2026/` files the progress table lists against your line, plus any
   form or statement your line uses first that the table forgot (add it to the table).

The 2025 files of the same name in `C:/us-tax/lines/`, `knowledge/`, `flowcharts/`, `mappings/` are the structural
template and a list of topics to check - **not** a source of truth. Every rule, amount, threshold, date, box and line number
must be re-read from the 2026 IRS documents. Say in the file when a 2026 edition doesn't exist yet and the 2025 one is used.

## Sources (IRS texts are the only reference - not YAMLs, not old docs, not memory, not the web)

- 2026 forms: `C:/us-tax/docs/IRS-Forms/2026/` (status: `_status-2026-12-01.csv`, `_status-statements-2026-12-02.csv`).
- 2026 instructions: `C:/us-tax/docs/books/2026/` (status csvs alongside). Form 1040 general instructions: `i1040gi.pdf`
  (IRS 2026 draft). Use Python `pypdf` to extract text and cite PDF page numbers.
- 2025 editions (fallback only): `C:/us-tax/docs/books/` (`<name>--2025.pdf`, `i1040gi_ty2025.pdf`) and `C:/us-tax/docs/IRS-Forms/`.
- Code: backend `C:/us-tax/us-tax-be/src/main/java/com/ustax/...` (`TaxReturnComputeService.java` is huge - grep, read
  ranges), `ReferenceData.java` for constants; UI `C:/us-tax/us-tax-ui/src/app/...`; statement mappers under the backend.

## Discrepancies: fix them

When the code differs from the 2026 IRS text, the IRS text wins (owner rule) - fix the code, no need to ask. Rules:

- Diagnose from the IRS text -> code; fix the real cause, not the symptom. Keep the change minimal and in the existing style.
- Do NOT add or delete a field on a statement form, a tax-return form preview, or a personal form without the owner's
  sign-off - list it under "owner decisions" in your report instead. Do not edit `form 8611`.
- `TaxReturnComputeService` is near the JVM 32,767 constant-pool limit - put new logic in a helper class, not in that file.
  Beware Java ternaries mixing `Boolean` and `boolean` (NPE on null).
- A new DB column needs a Liquibase `V###.sql` changeset registered in the master changelog (look at the latest V number
  in `us-tax-be/src/main/resources/db/changelog/changes/` (master: `db.changelog-master.xml`) and how they are registered).
- Tests: run the related Java unit tests (`cd C:/us-tax/us-tax-be && ./mvnw test -Dtest=ClassA,ClassB -q`), and the
  related e2e specs only (never the full regression): from `C:/us-tax/us-tax-be/e2e`,
  `npx playwright test --workers=1 --reporter=line --output=test-results-<unique> tests/<spec>.ts`, run through Bash with
  `dangerouslyDisableSandbox: true`; delete the `test-results-<unique>` folder afterwards. The backend (Quarkus dev mode,
  port 8080) and UI dev server (port 4200) are already running and live-reload - don't start or stop them. If a UI file
  changed, check the served bundle has the change before trusting an e2e pass. Add or update a test that pins each fix.
  Stale tests: fix the expectation only when the IRS text proves the test wrong.
- If a fix is too large or risky for this step, record it in `C:/us-tax/outstanding.md` (section "2026 documentation
  rebuild") with the line and the IRS source, and list it in the knowledge file section 8 as a Deviation with an id
  `D26-<line>-<n>`.
- Every item that needs an owner decision also goes, as a yes/no question, into `C:/us-tax/outstanding.md` section
  "2A. Owner decisions needed - 2026 documentation rebuild (questions)" as `Q<item number> (line <line>, item <n>)`.

## Commits (owner rules)

- Commit directly to `main` and push, in each repo you changed (`C:/us-tax/us-tax-be`, `C:/us-tax/us-tax-ui`, `C:/us-tax`).
- Stage files by name - never `git add -A` / `git add .` at a repo root. Never commit `UI-PRINCIPLES.md`, `pdfs/2026`,
  `docs/IRS-Forms/2026`, `docs/books/2026`, `statements_test_files`.
- Every commit message ends with a blank line and `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
- Code fixes: one commit per fix (backend/UI), plus a dated entry at the top of `C:/us-tax/history.md` (format: `## <ISO time>`
  then plain-language lines).
- Docs: commit your new files in `C:/us-tax` (stage by path) with `docs 2026 rebuild: line <line>`; update
  `_progress.md` (status DONE, fix commits, deferred items) in the same commit.
- Never deploy, never touch production or prod Postgres, never print secrets, keep the owner's personal details out of
  anything sent outside.

## Writing

Plain, short sentences. Name forms in full on first mention ("Form W-2, Wage and Tax Statement"). Name lines as
`Form 1040 line 1a`, `Schedule 1 line 8z`. Fictional examples only.

## Report back (short)

Files written; each discrepancy found with its IRS source and what you did (fixed + commit hash / deferred + id); tests
run and results; anything needing an owner decision. Don't paste the documents.
