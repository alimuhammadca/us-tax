# 2026 documentation rebuild - progress

Owner request 2026-12-06: learn `lines/`, `flowcharts/`, `knowledge/`, `mappings/` (tax year 2025), then rebuild them as
`lines_2026/`, `flowcharts_2026/`, `knowledge_2026/`, `mappings_2026/` from the 2026 IRS forms, instructions and statements,
going through the 2026 Form 1040 lines **one at a time, in order** (no parallel work), and fixing the implementation where a
discrepancy is found.

The 2026 Form 1040 income section has the same lines as 2025 (1a-1i, 1z, 2a-11a), so the set of files is the same.

Each step writes, for its line: `lines_2026/<line>.md`, `knowledge_2026/<line>.md`, `flowcharts_2026/<line>.md` (+ `.drawio`),
plus the `forms/` files and `mappings_2026/` files listed against it below (a form or statement is written with the first line
that uses it).

| # | Line | Also writes (forms/ and mappings) | Status | Code fixes (commits) | Deferred / owner decisions |
|---|---|---|---|---|---|
| 1 | 1a | mappings: w-2, w-2-as, w-2-gu, w-2-vi | DONE 2026-12-06 | be d757b02f (MFS: line 1a copies, line 8t, Sch 3 line 11, 8812 line 21, Sch 2 13k, statutory Sch C read only this return's W-2s; copies add Form 2106 excess / take off chapter 11 estate wages) | D26-1a-1 owner decision (new W-2 field for a box 1 NQDC distribution with blank box 11; outstanding 63); D26-1a-2 territory tax credit not supported (outstanding 64). Note: 2026 Schedule 2 renumbered (code K -> 13k, codes A/B/M/N -> 17c) - check at the Schedule 2 lines |
| 2 | 1b | (no statement - no mapping) | DONE 2026-12-06 | be 3aa42991 (community-property split of 1099-paid household rows under $3,000), be 836a543a (e2e); ui 1edfe68 ($3,000 in Employment help and Household employees screen), ui 3b22f78 (Employment screen 1099 hint follows the $3,000 rule) | D26-1b-1 owner decision (Form 8919 routing by total pay, no $3,000-test family / age / cash-only rules; outstanding 65). Note: household employer taxes are Schedule 2 line 17a in 2026 (was line 9) |
| 3 | 1c | forms: 4137 (added - first used by 1c) | DONE 2026-12-06 | be 43ace966 (Form 4137 line 1 only employers with unreported or allocated tips; no EIN block for a fully reported row), be 91f0f5ae (Form 4137 line 8 RRTA part capped at $184,500), be 2d3ce071 (e2e); ui 945ce4d (Tips help: don't add W-2 box 8 into tips received) | D26-1c-3 owner decision (tips from railroad work taxed on Form 4137; outstanding 66); D26-1c-4 owner decision (Form 4137 preview: no statement for more than five employers; outstanding 67). Note: Form 4137 tax is Schedule 2 line 16a in 2026, W-2 box 12 A/B tax line 17c |
| 4 | 1d | (no new form or statement; w-2 code II row updated) | DONE 2026-12-06 | be 19877e9c (home-sharing blocker counts qualified 1099 payments backed out without the election), be 85917a43 (1099-MISC Medicaid row without EIN kept off Schedule 1 line 8z), be 163b87cd (e2e); ui 66f6ff6 (help: 2026 W-2 instructions, EIC Step 5 line 2) | D26-1d-4 owner decision (head-count limit per foster home, not per person; outstanding 68). Note: Forms 1099-MISC / 1099-NEC Medicaid payments are mapped with line 8 |
| 5 | 1e | forms: 2441 | DONE 2026-12-06 | be 8e0afc57 (MFS not considered unmarried: own student / disabled months give Form 2441 deemed income), be 22cfe0ef (Form 2441 line A: line 9b credit for 2025 expenses kept on MFS without the exception, line 9a = 0), be d34ca04d (e2e); ui 101ec1c (help: other spouse's student months on MFS), ui 4ddc525 (other earned income / combat pay asked without benefits), ui 33a0c32 (Worksheet A help, 2025 AGI line 11a) | D26-2441-4 owner decision (one combat-pay election for credit and exclusion; outstanding 69 / Q69). Note: 2026 law already in code - $7,500 / $3,750 exclusion, 50%-20% line 8 schedules (joint / other), Worksheet A on the 2025 table |
| 6 | 1f | forms: 8839 (w-2 code T row updated) | DONE 2026-12-06 | be e6b58d52 (foreign child not final: code T stays on Form 8839 line 22 / 23, line 24 = 0, reaches line 1f), be bc2d4225 (Form 8839 line 5 finality year follows the return year), be 423e092a (year-relative texts / eligible-child birth year; worksheet line 9 advisory), be 635c45aa (e2e); ui cfdb656 (foreign not-final child saves), ui 05e66be (Form 8839 preview line 18b), ui 9b2a36a (help: 2026, tribal parity, corrected 2025 refundable credit) | D26-1f-2 owner decision (prior-year benefits worksheet line 9 on line 1f; outstanding 70 / Q70); D26-1f-3 owner decision (PYAB write-in; outstanding 71 / Q71). Note: 2026 amounts already in code ($17,670 / $265,080 / $5,120); new Schedule 3-A and line 18b; Form 8839 line 30 / Schedule 3-A at line 30 |
| 7 | 1g | forms: 8919 (added - first used by 1g) | DONE 2026-12-06 | be 38fcfb97 (community-property MFS: Form 8919 wages split on line 1g, Form 8958 rows; form and tax stay with the earner), be e3a5c3b9 (Form 8919 line 8 RRTA part capped at $184,500), be 99733fb5 (e2e); ui 5d9a363 (Uncollected Social Security preview uses the $184,500 wage base) | None open; no owner decision. Note: Form 8919 tax is Schedule 2 line 16b in 2026 (was line 6); Form 8919 workers' 1099 tips / overtime go on Schedule 1-A lines 4 / 16 (check at line 13b); IRA compensation on a community-property MFS return follows the split per-person amount (check at line 10, Schedule 1 line 20) |
| 8 | 1h | forms: 2106 | DONE 2026-12-06 | be 04bedf14 (age 60-63 SIMPLE catch-up $5,250 for every SIMPLE plan), be 2be6508d (community-property MFS: line 1h pay part split by the wages %, 1099-R part by the pension %, Form 8958 rows, other spouse's disability share off line 5b; late code P / Trump write-ins), be 3cb4d65f (Form 2106: reservist actual-expense car capped at the mileage rate; flag names the return year), be 639443dd (e2e); ui 3257f57 (Other earned income screen / help 2026 limits and code TA; Schedule H help comment $184,500) | D26-2106-3 deferred (printed Form 2106 lines 3 / 5 / 8 / 9 not showing the reservist caps; outstanding 72); no owner decision. Note: 2026 adds the Trump account excess (W-2 code TA over $2,500) to line 1h - already in code; 2026 mileage 72.5 / 76 cents already in code; Schedule A impairment line is 17j in 2026 (i2106 draft still says 16); code P answer key `receivedAfterApril15_2025` kept (field name) |
| 9 | 1i | (no new form or statement; w-2 code Q row updated) | DONE 2026-12-06 | be 94d9ac03 (spouse's combat pay election only on a joint return - HOH / single / QSS printed $0), be 60b782d1 (e2e); ui a07d51f (help: the election is for the EIC only; Form 2441 own choice, IRA limit always counts it) | None open; no owner decision (Form 2441 elections stay Q69 from line 1e). Note: 2026 EIC claims attach Schedule 3-A (not when the IRS figures the EIC) - check at line 27a; Schedule A sales tax table income still on the 2025 instructions |
| 10 | 1z | (no new form or statement) | DONE 2026-12-06 | be 935f57a1 (EIC Step 5 line 1 = line 1z: blank box a W-2, chapter 11 estate wages, Form 2106 excess), be 6b39d1d2 (Form 4562 line 11 wages = line 1a: inmate wages out), be 45869901 (Schedule 8812 earned income disregards community property), be b85be1ec (e2e) | D26-1z-4 deferred (Form 2441 per-person earned income rebuild; outstanding 73); D26-1z-5 deferred (other spouse's statutory W-2 share on a community-property MFS return goes to line 1a; needs Pub. 555; outstanding 74); no owner decision. Note: the 2026 i1040gi EIC text says only "line 1z" - Pub. 596's community-property rule for the EIC to be checked at line 27a |
| 11 | 2a | mappings: 1099-int, 1099-oid | DONE 2026-12-06 | be 5ea455c6 (tax-exempt OID bond: box 6 off box 11, box 10 off the box 2 interest - also the child's Form 8814 line 1b), be 224a4c7d (Form 8962 line 2b adds a Form 8814 child: line 1b + lesser of line 4 / $2,700 when line 4 > $1,350), be 64165ac3 (Form 8962 dependents' Chart B test caps earned income at $15,650), be 9c52e6c1 (e2e); ui 6304b65 (Interest income tax-exempt estimate and help) | None open; no owner decision. Note: 1099-INT / 1099-OID forms stay Rev. January 2024 (instructions Rev. December 2026: $2,000 threshold for trade-or-business interest in box 1 - line 2b); Form 1099-DIV box 12 (line 2a) is mapped with line 3a; the child's nontaxable social security for Form 8962 is not asked (advisory) |
| 12 | 2b | forms: schedule-b, 8815 | | | |
| 13 | 3a | mappings: 1099-div | | | |
| 14 | 3b | | | | |
| 15 | 3c | forms: 8814 | | | |
| 16 | 4a | mappings: 1099-r, 5498 | | | |
| 17 | 4b | forms: 8606 | | | |
| 18 | 4c | | | | |
| 19 | 5a | mappings: rrb-1099-r | | | |
| 20 | 5b | forms: 4972 | | | |
| 21 | 5c | | | | |
| 22 | 6a | mappings: ssa-1099, rrb-1099 | | | |
| 23 | 6b | | | | |
| 24 | 6c | | | | |
| 25 | 6d | | | | |
| 26 | 7a | forms: schedule-d, 8949, 4797, 6781, 8824, 6252, 4684; mappings: 1099-b, 1099-da, 1099-s, 2439, 3921, 3922, 1099-cap | | | |
| 27 | 7b | | | | |
| 28 | 8 | forms: schedule-c, schedule-e, schedule-f, schedule-se, 4835, 8582, 6198, 172, 461, 982, 8853, 8889, 2555, 4562, 8829, 7206, 3903; mappings: 1099-g, 1099-k, 1099-nec, 1099-misc, 1099-c, 1099-a, 1099-ltc, 1099-sa, 1099-q, 1099-qa, 1099-ls, 1099-sb, 1099-ptr, w-2g, 1042-s, schedule-k1-1041, schedule-k1-1065, schedule-k1-1065-slot-map-correct, schedule-k1-1120s, 5498-sa, 5498-esa, 5498-qa | | | |
| 29 | 9 | | | | |
| 30 | 10 | mappings: 1098-e, 1098-t, 1098, 1098-c, 1098-q, 1095-a, 1095-b, 1095-c, 1097-btc | | | |
| 31 | 11a | | | | |

Line 8 may be split into several sequential steps (8a-8z groups) because of its size.
