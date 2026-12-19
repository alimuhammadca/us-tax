# Research brief (read-only): what does the IRS want, and what do TurboTax and H&R Block do?

You are researching product questions for a US tax return web app (tax year 2026, self-filing; repos `C:/us-tax/us-tax-be` backend, `C:/us-tax/us-tax-ui` UI). The owner said: "for each question find out what the IRS would want, and what other software (H&R Block and TurboTax) would do." You change NOTHING: no edits, no Maven, no tests, no e2e, no git. Read only. Never start a background job. You cannot write files outside the repos, so your final message IS the report.

## Sources, in this order of authority
1. IRS texts on disk: `C:/us-tax/docs/books/2026/` (2026 instructions and publications; `<stem>--dft.pdf` = IRS draft), `C:/us-tax/docs/books/` (older / continuous-use editions, `<name>--2025` = 2025 edition), `C:/us-tax/docs/IRS-Forms/2026/` (forms). Use `pdftotext` (or Python) to extract text and grep. If the 2026 edition is missing, use the latest on file and say which edition. If nothing on disk covers the point, you MAY fetch from irs.gov only (WebFetch/WebSearch if you have them; send no personal or project details) and say so; otherwise say "not on file".
2. TurboTax: `C:/us-tax/ux-research/turbotax-2024/` (walkthrough.md, ux-findings.md, screens/, and `static/` = 5,503 decoded interview screens - grep it, it is the richest source), `C:/us-tax/turbotax.md`, `C:/us-tax/Maaz/screens.md` (OCR; only the prompt column is reliable), `C:/us-tax/Maaz/turbo_tax/**` (YAML companions).
3. H&R Block: `C:/us-tax/ux-research/hrblock-2025/` (walkthrough.md, ux-findings.md, screens/), `C:/us-tax/H&RBlock2025.md` (Appendix C = every screen + data fields), and the installed program's interview screens, gzip-compressed `.cxml` under `C:/Program Files (x86)/HRBlock2025/Program/US/Screens` (decompress with Python gzip to read; grep the decompressed text - these hold the real questions, error checks and help text). Also `C:/us-tax/ux-research/cross-product-patterns.md`.
4. The app's own code, only to state precisely what it does today when the question text leaves it unclear. The questions are written up in `C:/us-tax/outstanding.md` (entry numbers given per question; grep `^N-33\.` etc.).

## For EACH question report
- **IRS:** the exact sentence(s), with file name (and edition). If the IRS text settles the question, say which way. If e-file rules matter (the IRS rejects e-filed returns for some blanks - e.g. Publication 4164 / MeF business rules, if on file), say so.
- **TurboTax:** what it does, with the file / screen you found it in and a short quote of the screen text. If you could not find it, say "not found in the studies" - do NOT guess from general knowledge, and do not present memory as evidence. If you have a recollection from general knowledge, label it clearly "from general knowledge, not verified".
- **H&R Block:** same.
- **Verdict:** one of: SETTLED BY IRS TEXT (which way) / IRS SILENT, BOTH COMPETITORS AGREE (which way) / IRS SILENT, COMPETITORS DIFFER OR UNKNOWN (so the owner must decide) - plus one sentence of recommendation and whether it differs from the recommendation written in outstanding.md.
Keep each question to about 12-20 lines. Be honest about what you did not find. End with a short table: question, verdict, recommended answer.

## Your questions
