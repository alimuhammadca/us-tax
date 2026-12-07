# Schedule EIC (Form 1040) - Earned Income Credit, Qualifying Child Information

Tax year 2026. What the IRS requires. How the app does it: `C:/us-tax/knowledge_2026/forms/schedule-eic.md`. Picture:
`C:/us-tax/flowcharts_2026/forms/schedule-eic.md`. The line it supports: `lines_2026/27abc.md`.

Sources: `docs/IRS-Forms/2026/f1040sei.pdf` (IRS final 2026, "Created 5/28/26") p. 1-2; `docs/books/2026/i1040gi.pdf` (draft) p. 44-49.

---

## 1. At a glance

Schedule EIC gives the IRS the facts about each qualifying child used for the EIC. It does not figure anything. Up to three children
("If you have more than three qualifying children, you have to list only three to get the maximum credit").

## 2. Lines (2026 form, p. 1)

| Line | Entry |
|---|---|
| 1 | Child's first and last name |
| 2 | Child's SSN - must be an SSN valid for EIC "unless the child was born and died in 2026 or you are claiming the self-only EIC"; born and died in 2026 without an SSN: "Died" and attach a birth / death certificate or hospital records |
| 3 | Child's year of birth - "If born after **2007** and the child is younger than you (or your spouse if filing jointly), skip lines 4a and 4b; go to line 5" (2025 form: after 2006) |
| 4a | "Was the child under age 24 at the end of 2026, a student, and younger than you (or your spouse if filing jointly)?" Yes -> line 5; No -> 4b |
| 4b | "Was the child permanently and totally disabled during any part of 2026?" Yes -> line 5; No -> "The child is not a qualifying child" |
| 5 | Relationship (son, daughter, grandchild, niece, nephew, eligible foster child, etc.) |
| 6 | Months the child lived with you in the United States during 2026 - more than half the year but less than 7 months: "7"; born or died in 2026 and your home was the child's home for more than half the time alive: "12"; not more than 12 |

## 3. When it is attached

"Complete and attach to Form 1040 or 1040-SR only if you have a qualifying child" (p. 1), including when the child doesn't have a valid
SSN - the **self-only EIC with a qualifying child** (p. 2): "complete and attach Schedule EIC ... Complete line 1 and lines 2 through 6 for
Child 1. If Child 1 has an ITIN, an ATIN, or an SSN that is not considered a valid SSN ... enter it on line 2. Otherwise, leave line 2
blank." Also attached when the IRS figures the credit ("EIC" on line 27a, `i1040gi.pdf p. 47`).

## 4. Worked example

Child Gale (fictional), born 2015, SSN 000-00-0001, son, lived with the filer 12 months: line 3 "2015" -> skip 4a / 4b; line 5 "Son";
line 6 "12". A child born 2007 who is a full-time student (age 19 at the end of 2026): line 3 "2007" -> not skipped; line 4a **Yes**.

## 5. IRS sources

`docs/IRS-Forms/2026/f1040sei.pdf` p. 1-2; `docs/books/2026/i1040gi.pdf` p. 44-49.
