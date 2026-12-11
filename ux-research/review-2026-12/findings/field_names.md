# Field names (identifiers) through the layers - review 2026-12-10

Reviewer scope: the **names** a field carries (not its visible label) in the shared YAMLs, the UI, the semantic PDF
field maps, the backend and the database. Analysis only; nothing in the app, the YAMLs or the database was changed.
Everything here is **from code, not seen live**. Proposed names are **naming suggestions, not tax advice** - each one
was taken from the visible label or the printed IRS line text and must be checked against the 2026 form before use.

Owner's rule being tested: *"field names are supposed to be human readable semantic names"* - a name says what the
value means (`mortgageInterestPaidAmount`), not where it sits (`line8a`, `box12`, `f1_01`, `Page1 0 F1 01 0`).

## How it was measured

Scripts (Python, `PYTHONIOENCODING=utf-8`) in `C:/us-tax/ux-research/review-2026-12/fieldnames/`:

| Script | What it sweeps |
|---|---|
| `common.py` | tokenizer (camelCase / snake_case / kebab-case -> words) and the problem classifier |
| `01_yaml.py` | `C:/us-tax/yamls/*.yaml` - form ids, section ids, field ids (with type and label) |
| `02_ui.py` | `us-tax-ui/src/app/forms/**` and `src/app/data/*` - `ngModel` targets, `formControlName`, config `key:` lists, `pdfRaw[...]` keys, `data-testid` / `data-form-id`, TypeScript interface properties (input models and the output shapes the return previews read), issue (flag) codes |
| `03_pdf.py` | `C:/us-tax/pdfs/**/*semantic*.csv`, `us-tax-ui/public/irs/*.csv`, `us-tax-ui/public/irs/*_elements.json` |
| `04_backend_db.py` | entity fields + `@Column` names (= database columns), payload/JSON keys in the personal and statement mappers, output model fields (`model/output/`, the JSON the UI reads), output mappers, backend `yaml/` |
| `06_finalize.py` | cross-layer joins, corpus passes (clipped words, same name / different type, unit suffix), inventory + summary |
| `07_report_numbers.py` | prints the numbers quoted below |

Outputs in `C:/us-tax/ux-research/review-2026-12/data/`:
`fieldnames_inventory.csv` (96,425 rows: layer, screen/form/table, name, file:line, kind, type, problem classes, detail),
`fieldnames_summary.csv` (per layer, per layer+kind, per screen/table: totals, count per class, % clean),
`fieldnames_joins.csv` (every explicit name pair across layers, same / different and why),
`fieldnames_vocabulary.csv` (which word each layer uses for the same idea).

Problem classes (machine-assigned): `opaque` (only position words and numbers - `box1`, `line9`, `page1_0_f1_01_0`),
`line_ref` (a line / box / part / column number inside a name that also has meaning), `numeric_suffix`, `single_letter`,
`year_in_name`, `abbreviation`, `tax_acronym`, `double_meaning` (`amt`, `st`, `sep`, `se`, `inc`...), `boolean_as_noun`,
`boolean_suffix_style` (`...Flag`, `...Checkbox`), `negative_name`, `unit_suffix_missing`, `person_word_drift`,
`casing_drift`, `acronym_caps_drift` (`TIN` vs `Tin`), `cross_layer_mismatch`, `cross_layer_orphan`, `too_long` (> 60),
`truncated_candidate`, `typo_candidate`, `duplicate_suffix`, `same_name_different_type`.

Two "clean" percentages are given. **Strict** = no class at all. **Accepted ignored** = tax acronyms are forgiven
everywhere, and in the PDF maps a line number, abbreviation or casing difference is forgiven too (a PDF box name may
honestly carry its line; it is judged only on being opaque, clipped or too long).

## The numbers per layer

| Layer | Names | Clean (strict) | Clean (accepted ignored) | Biggest classes |
|---|---:|---:|---:|---|
| 1 Shared intake YAMLs (147 files) | 5,476 | 62.8% | 68.4% | line_ref 899, not found in any other layer 535, tax_acronym 455, boolean_as_noun 246 |
| 2 UI (263 screens / config files) | 9,992 | 52.8% | 57.2% | line_ref 2,353, opaque 858, tax_acronym 689, abbreviation 506, negative 346 |
| 3 Semantic PDF maps (4 copies) | 53,431 | 3.8% | 70.0% | line_ref 42,530, opaque 11,654, clipped words 1,651, too long 1,492 |
| 4 Backend (entities, JSON keys, output model, backend YAML) | 17,979 | 59.0% | 62.4% | line_ref 4,567, cross_layer_mismatch 1,188, tax_acronym 1,013, abbreviation 542, opaque 296 |
| 5 Database (353 of 362 tables) | 9,547 | 63.4% | 66.9% | line_ref 2,293, abbreviation 371, boolean_as_noun 347, too_long 138, cut off at 63 characters 126 |
| **All** | **96,425** | | | |

Without the PDF maps: 42,994 names, 25,377 clean (59%); 10,112 carry a line / box number; 1,248 are purely positional.

By kind (the rows that matter most):

| Kind | Names | Clean (accepted ignored) |
|---|---:|---:|
| UI statement config keys (`capital-statement-configs.ts`, K-1 lists) | 1,306 | **1.7%** |
| Backend output JSON keys (what the return previews read) | 2,199 | **27.5%** |
| UI statement `pdfRaw` keys (43 statement screens) | 1,147 | 41.4% |
| UI return-preview view shapes (65 previews) | 1,515 | 44.0% |
| Database `out_*` columns | 2,305 | 46.2% |
| Backend statement payload keys | 2,815 | 58.5% |
| Database `se_*` (statement) columns | 3,122 | 66.0% |
| YAML field ids | 4,663 | 65.0% |
| Backend personal payload keys | 2,894 | 74.0% |
| Database `pf_*` (personal input) columns | 3,961 | 78.4% |
| UI personal model keys (static `ngModel`) | 1,760 | 83.4% |
| YAML section ids | 666 | 93.4% |

Reading: **personal input screens are the healthiest area (about 4 in 5 names are plain words); statements and
computed return forms are the weakest (about half the names are positions).**

Cross-layer joins (where the code states the pair explicitly):

| Join | Pairs | Same | Different |
|---|---:|---:|---|
| Payload (JSON) key <-> entity field, personal + statement mappers | 10,571 | 9,744 (92.2%) | 827: 421 different words, 369 capital letters only (`recipientTIN` / `recipientTin`), 37 person prefix only |
| Entity field <-> database column | 7,640 | 7,425 (97.2%) | 215 different words (126 of them because the column was cut at 63 characters); 795 more differ only in where the underscore falls (`form5329...` / `form_5329_...`) |
| Output JSON key <-> `out_*` entity field | 1,797 | 1,148 (63.9%) | 649: 363 different words, 208 line number only in the column, 39 line number only in the JSON key, 39 a **different line number on each side** |
| YAML field id -> UI source / backend string keys | 4,663 | 3,919 in both | 535 found in neither, 146 not in the UI, 63 not in the backend |
| YAML file name <-> the form id inside it | 147 | 43 | 80 differ by the line prefix, 24 different or no `name:` |

## The worst 20 screens / tables

Counted on names with a non-accepted problem; a form that shows up in several layers is listed once with each layer.

| # | Screen / table (layer) | Names | With a problem | Main problem |
|---:|---|---:|---:|---|
| 1 | `capital-statement-configs.ts` (UI; Forms 2555, 4684, 4797, 6252, 6781, 8824, 8853, 8889, K-1s) | 1,016 | 1,007 | raw PDF paths as keys **and** as labels |
| 2 | `se_form_4797` / `SeForm4797` / `Form4797Mapper` (DB, entity, mapper) | 194 | 184 | every name is `partiii_line26f_property_a_...`; 95 too long, 93 cut off at 63 characters |
| 3 | `se_form_4684` / `SeForm4684` / mapper | 172 | 151 | `partb_line23_..._property_b` |
| 4 | `se_schedule_k1_1065` + UI `form-schedule-k1-1065` + mapper | 139 / 113 | 116 / 104 | `part3Line20Row2Amount` |
| 5 | `se_schedule_k1_1120s` + UI + mapper | 134 / 117 | 110 / 107 | same pattern |
| 6 | `out_form_1040` / `OutForm1040` | 181 | 102 | trailing line numbers (`tac_total_tax_24a`), group prefixes `tac_`, `pay_` |
| 7 | `out_schedule_1` / `OutSchedule1` | 92 | 86 | `add_inc_...`, `adj_..._14` |
| 8 | `se_schedule_k1_1041` + UI + mapper | 99 / 75 | 75 / 66 | `part3Line...` |
| 9 | `out_form_5329` / `Form5329` / `form-tax-return-5329` | 95 / 73 / 68 | 77 / 64 / 57 | `tp_line24`, `part_i_line3` |
| 10 | `Form1099DaMapper` payload keys | 66 | 66 | snake_case keys in a camelCase layer; 56 differ from the entity field |
| 11 | `se_form_6781` / entity / mapper | 79 | 65 | `parti_line7_combine_lines_5_and_6` |
| 12 | `se_form_8824` / entity / mapper | 71 | 61 | line numbers; 13 cut off |
| 13 | `StandardDeductionsMapper` payload keys | 216 | 61 | 29 keys differ from the entity field; `...HeadShare` |
| 14 | YAML `4abc-ira-income-taxpayer` | 124 | 59 | 31 line numbers, 25 ids found in no other layer |
| 15 | YAML `5695-energy-credit-spouse` | 96 | 57 | 55 ids found in no other layer |
| 16 | `model/output/Form8801` | 62 | 57 | 55 fields are just `line7` ... `line26` |
| 17 | `model/output/Schedule1AdditionalIncome` | 57 | 57 | all 57 JSON keys differ from the column |
| 18 | `model/output/Form6251` + `form-tax-return-6251` | 57 / 55 | 55 / 54 | `line2a...` on every field |
| 19 | YAML `7ab-capital-gain-loss-taxpayer` | 133 | 55 | 36 line numbers, 26 ids in no other layer |
| 20 | YAML `10-income-adjustments-taxpayer` / `-spouse` | 96 / 93 | 53 / 52 | 46 / 45 `...Line24b` style ids |

PDF maps are ranked separately (finding FN-3).

---

## Findings

### FN-1 Statement screens keep two names for every box, and the one the screen uses is the box number
- Screen(s): 43 statement screens that bind `pdfRaw[...]`, e.g. Form 1099-INT `us-tax-ui/src/app/forms/form-1099-int.component.ts:51` (`pdfRaw['box1']`), Form W-2 `form-w-2.component.ts:62`, Form 1098 `form-1098.component.ts:71`.
- Kind: Naming | Severity: Medium
- What is there: 1,147 `pdfRaw` keys; 356 are only a box number (`box1`, `box8`, `box13c`, `box5e`), 201 more are a box number plus a word (`box15_eid_1`, `box12a_code`), 46 end in a counter (`state1`, `stateid1`, `payer_state_no_2`). The backend already has the plain name for the same value: `Form1098Mapper.java:145` saves `mortgageInterestReceivedAmount`.
- Why it hurts: one value has two names inside one screen, with hand-written code to copy between them. The house notes already record three defect families born here ("a rendered pdfRaw key no sync writes", "UI-bound field with no backend column", "label-matched fill needs a scope guard").
- Suggested direction: one name per box, the backend's semantic one, used as the binding key on the statement screen; the box number stays where it belongs - in the printed label. Layout does not change.
- How many screens share it: 43.

### FN-2 Raw PDF paths are used as keys, labels and help text for nine forms and three K-1s
- Screen(s): `us-tax-ui/src/app/forms/capital-statement-configs.ts` - Form 8853 from line 4910 (first field `page1_0_f1_01_0` / label "Page1 0 F1 01 0" at 4919-4920), Form 8889 from 5179 (first label "Page1 0 C1 1 0" at 5189); rendered through `form-capital-statement.component.ts` and `components/official-statement-view.component.ts:242`.
- Kind: Naming | Severity: High (two of the forms are reachable)
- What is there (confirmed and counted): positional labels of the shape "Page1 0 F1 01 0" on **Form 8853: 38 of 38 fields; Form 8889: 27 of 27**; also 2555: 160/160, 4684: 162/162, 4797: 182/182, 6252: 49/49, 6781: 71/71, 8824: 63/63, Schedule K-1 (1041): 74/82, K-1 (1065): 111/119, K-1 (1120-S): 114/122. Total 1,051 positional labels and the same number of help lines such as `Enter the value printed for "Page1 0 F1 01 0" on Form 8853.` Form 2439 (9 fields) and Form 1099-DA (112) are clean. `shell.component.ts:1219-1223` offers 2439, 8853 and 8889 through this component; a comment there says 4684 / 4797 / 6781 / 8824 are deliberately not offered.
- Why it hurts: for 8853 and 8889 the shared viewer builds every visible label from the key (`toLabel`: underscores to spaces, first letters capitalised) and decides whether a box is a checkbox, an amount or multi-line by **searching the key for words** (`/(c2_|_cb|c6_|c7_|c8_)/`, `/(box|amount|income|tax...)/`, lines 264-274). A positional key therefore gives a meaningless label and the wrong kind of box. Side observation for whoever owns that screen: the non-2439 branch passes `formNumber="2439"` and the Form 2439 title to the viewer (`form-capital-statement.component.ts:141`).
- Suggested direction: give these forms real names from the printed line text before anything else is renamed; never derive a label or a field type from a key.
- How many screens share it: 12 configs (2 reachable today).

### FN-3 About a third of the "semantic" PDF names are still the raw AcroForm path
- Screen(s): `us-tax-ui/public/irs/*_field_map_semantic.csv` (133 files), `public/irs/*_elements.json` (101), `C:/us-tax/pdfs/*.csv` (139) and `pdfs/2026/*.csv` (130).
- Kind: Naming | Severity: Medium
- What is there: in the CSVs served to the UI, 3,766 of 13,429 names (28%) are positional; 50 files contain some and **39 files are more than half positional**. Fully positional (every name): Form 1095-B 355, 1095-C 306, W-2 272, 1099-R 192, 1099-B 163, W-2G 159, 1099-K 151, 8621 151, 1099-MISC 119, 8283 117, K-1 (1120-S) 114, K-1 (1065) 111, 8862 109, 1099-G 100, 8978 91, 1095-A 81, 1099-NEC 80, K-1 (1041) 74. Example: `topmos_subform_0_copy2_0_box14_rea_order_0_f2_22_0` (fw2) - the raw path with letters dropped ("topmos", "cop", "righ", "lef", "rea"); 490 such clipped names in the served set, 1,651 across all copies. 214 names end in `_dup_2`. 1,492 are longer than 60 characters.
  The pure-HTML return previews are better: in `*_elements.json` 449 of 10,492 names (4.3%) are positional, in 20 files - worst Form 4562 (106 of 277), 8379 (63 of 71), 6765 (50 of 270), Schedule 1040-S (35 of 208), **8828 (33 of 33), 8615 (32 of 32)**, 172 (32 of 109), 8941 (22 of 28), 2210 (11).
- Why it hurts: these names are the join key between computed values and boxes; a positional or mis-numbered one is filled by guesswork (house note: "semantic CSV names may follow an old layout"). They also reach the user - see FN-9.
- Suggested direction: PDF box names follow one pattern, `line<no>_<meaning>` (the line number is welcome here because the name identifies a box); a name with no meaning word fails the check. Fix first the files a return preview uses (the 20 elements files), then statements.
- How many share it: 50 served CSVs, 20 elements files. The four copies of the maps (pdfs root, pdfs/2026, public CSV, public elements) do not hold the same names - fw2 has 272 names in one copy and 568 in another.

### FN-4 The JSON keys the return previews read still carry last year's line numbers
- Screen(s): `us-tax-be/src/main/java/com/ustax/model/output/Schedule1A.java:34` (`line13TipsDeduction`), `Form8962.java:38` (`line5FederalPovertyLine`); read by `us-tax-ui/src/app/forms/form-tax-return-schedule-1a.component.ts:136,403` and `form-tax-return-8962.component.ts:111,265`.
- Kind: Naming | Severity: Medium
- What is there: V742 renamed 125 database columns to the 2026 line numbers (`renamed_columns.csv`: Schedule 2 35, Schedule 1-A 34, pf_line16_tax 21, pf_energy_credit 12, Schedule 3 7, Form 1040 5, 8962 4, Schedule A 4, 8839 1, Schedule R 1, pf_standard_deductions 1). The entity fields followed; the output model (the JSON) did not. 39 pairs now show a different line on each side, 34 of them on Schedule 1-A: JSON `line13TipsDeduction` -> column `line15_tips_deduction`; `line21OvertimeDeduction` -> `line27_...`; `line30CarLoanInterestDeduction` -> `line36_...`; `line37EnhancedSeniorDeduction` -> `line43_...`; `line38Total` -> `line44_total`; Form 8962 `line5FederalPovertyLine` -> `line4_federal_poverty_line`. The UI then writes the old-number key into the new-number box: `v['line4_federal_poverty_line_amount'] = a(form.line5FederalPovertyLine)`.
  Input side, same drift: YAML / payload `schedule2Line17qForm8621Line24Interest` (`yamls/16-tax-taxpayer.yaml:269`, label "Line 19b (2025 17q)") is stored in entity field `schedule2Line19bForm8621Line24Interest` (`Line16TaxMapper.java:141`); 9 more `schedule2Line17x...` ids have a label that says "Line 13x (2025 17x)". In the YAMLs, 23 of 421 ids that name a line disagree with the line in their own label.
- Why it hurts: three numbers for one value (JSON, column, printed box). The next person reads "line 13" and fills line 13. The displayed result is right today only because each preview maps by hand.
- Suggested direction: take the line number out of the JSON key and the entity field altogether (`tipsDeductionAmount`); the line number lives in one place - the PDF box name (FN-3) - so next year's renumbering changes one mapping file, not four layers.
- How many share it: 39 pairs with conflicting numbers, 208 more where only the column has a number, 972 output JSON keys with a line number in all.

### FN-5 Computed return forms are stored as `line9`, `line10a`, `tp_line24`
- Screen(s): `model/output/Form8801.java:27-60` (55 fields named only `line7` ... ), `entity/OutForm8912.java:65` (`line9`), `entity/OutForm5329.java:207,263` (`part_i_line3`, `tp_line24`), `model/output/Form4868.java:32` (`Boolean line8`), `model/output/ScheduleD.java:19` (`line8b`).
- Kind: Naming | Severity: Medium
- What is there: 187 output JSON keys and 84 `out_*` columns are a bare line number; 104 properties in 65 return-preview view shapes repeat them. `Form4868` shows both habits in one class: `line4`...`line7` are amounts, `line8` is a yes/no, and the entity calls the same values `estimatedTotalTaxLiability2025` and `outOfCountryFlag`.
- Why it hurts: a bare number cannot be checked by reading; it silently goes wrong when the IRS renumbers (FN-4); and it gives the e-file mapping nothing to match on.
- Suggested direction: meaning first, taken from the printed line text; the per-form line number moves to the PDF box map.
- How many share it: 97 `out_*` tables; `out_*` columns are 46% clean, output JSON keys 27.5%.

### FN-6 Names carry a year, and for most of them the year is now wrong
- Screen(s): `yamls/1e-childcare-expenses.yaml:323` (`prior2024Agi`, label "2025 adjusted gross income"), `yamls/8-other-incomes-spouse.yaml:80` (`repaidUnemploymentOverpaymentIn2025`, label "...in 2026?"), `yamls/12abcde-standard-deductions-taxpayer.yaml:220` (`stateLocalEstimatedTaxPaid2025`, label "...during 2026"), `entity/OutForm2441.java:83` (`line14_forfeited_or_carried_to_2025`), `entity/OutForm4868.java:48` (`estimated_total_tax_liability_2025`).
- Kind: Naming | Severity: Medium
- What is there: 396 names outside the PDF maps contain a year (YAML 73, UI 98, backend 149, DB 76); "2025" 142 times and "2024" 118 times. In the YAMLs, **53 of the 73 ids with a year disagree with the year in their own label** - the label was moved to 2026, the id was not. `left_alone_columns.csv` already lists about 25 column groups of this kind. A few years are law, not tax year, and are fine: `bornBefore1936`, `...Pre2018Portion`, `...AfterMay1997`, `homeAcquisitionDebtPre2017...`.
- Why it hurts: `prior2024Agi` holding the 2025 figure is a trap for every reader and every test seed; the same rename will be needed again each January.
- Suggested direction: relative words - `priorYear`, `taxYear`, `nextYear`, `twoYearsPrior` (`priorYearAgiAmount`, `carriedToNextYearAmount`). A literal year is allowed only when the law fixes it.
- How many share it: about 330 names once the legal years are set aside.

### FN-7 The same field has different names in different layers
- Screen(s): `EducationCreditsMapper.java:122` (`institution2AddressForeignProvinceLine22` -> `institution2AddressForeignProvince`; 78 such pairs in this mapper), `AdoptionExpensesMapper.java:102` (`employerHasQualifiedAdoptionAssistanceProgram` -> `employerHasQaap`), `KiddieIncomeMapper.java:183` (`hasFbarRequirement` -> `schBFbarRequired`), `W2gMapper.java:162` (`secondIdentificationNumber` -> `box12SecondIdentificationNumber`), `Form5498SaMapper.java:115` (`recipientTIN` -> `participantTin`), `AddressMapper.java:67` (`state` -> `stateCode`), `ExtensionOfTimeMapper.java` (`taxpayerExtensionPaymentAmount` -> `extensionPaymentAmount`).
- Kind: Naming | Severity: Medium
- What is there: 827 of 10,571 payload-key / entity-field pairs differ: 421 in the words, 369 only in capitals (`recipientTIN`, `employerEIN`, `coveredDOB`, `basisReportedToIRS`, `section199AW2WagesAmount` on the JSON side; `Tin`, `Ein`, `Dob`, `Irs`, `199a` on the entity side), 37 only in a `spouse` prefix. Worst mappers: EducationCredits 78, Form1099Da 56, StandardDeductions 54, OtherEarnedIncome 50, InvestmentInterestExpense 28, W2g 24. Database side: 215 columns differ from the entity field in words - `rmd_spouse_sole_beneficiary_10yr_younger` / `rmdSpouseSoleBeneficiaryMoreThan10YearsYounger`, `line7_gbc_reduction` / `line7GeneralBusinessCreditReduction`, `line8_fifty_pct_max_25000` / `line8FiftyPercentOfLine7Max25000`, `line13a_nontaxable_social_security` / `line13a`.
- Why it hurts: every hand-written pair is a place for a value to be saved under one name and read under another (house note: "grep the mapper for seed field names"). `git grep` for a name finds half the uses.
- Suggested direction: one name per field, identical in YAML, UI, JSON and entity; the column is the same name in snake_case; a test proves it (see Enforcement).
- How many share it: 827 + 215 pairs; 649 more on the output side (FN-4).

### FN-8 The YAML specs have drifted from the code they describe
- Screen(s): `C:/us-tax/yamls/` - e.g. `5695-energy-credit-spouse.yaml` (55 of 96 ids found nowhere else), `7ab-capital-gain-loss-taxpayer.yaml` (26), `4abc-ira-income-taxpayer.yaml` (25); file `13a-qualified-business-income-taxpayer.yaml` (inside: `name: qbi-deduction-taxpayer`), `13b-additional-deductions-taxpayer.yaml`.
- Kind: Naming | Severity: Low (documentation), Medium for the two mis-numbered files
- What is there: 535 of 4,663 field ids (11.5%) appear in neither the UI source nor any backend string; 146 more are missing from the UI and 63 from the backend. Only 43 of 147 files have a file name equal to the form id inside; 80 differ by the line prefix; 24 differ otherwise or have no id (`8615-kiddie-income-taxpayer.yaml` holds `kiddie-income-dependent`; `you-taxpayer-information.yaml` holds `you`). 42 file names start with a Form 1040 line number, and at least two are wrong for 2026: the QBI file says **13a** (QBI is line 13b in 2026) and the additional-deductions file says **13b** (now 13a). Two files do not parse as YAML at all: `3ab-dividend-income-spouse.yaml` (line 107) and `3ab-dividend-income-taxpayer.yaml` (line 153). Many of the orphans are `computed...` / `imported...` ids in the backend-only sections.
- Why it hurts: the YAMLs are described as the shared intake spec; one id in nine is no longer real, so they cannot be used as the source for a rename or a lint.
- Suggested direction: either regenerate the YAML ids from the mapper keys (then they can drive the lint) or mark them reference-only. Drop line prefixes from file names (`qbi-deduction-taxpayer.yaml`).
- How many share it: 147 files.

### FN-9 Where a bad name reaches the user
- Kind: Naming / Trust | Severity: High for a and b, Medium for the rest
- a. **Labels built from keys.** `components/official-statement-view.component.ts:242-254` turns a key into a label and lines 264-274 guess the box type from words in the key. Used for Forms 8853 and 8889 (FN-2). From code: the user would read "Page1 0 F1 01 0".
- b. **Help text built from labels built from keys.** 1,051 help lines in `capital-statement-configs.ts` of the form `Enter the value printed for "Page1 0 F1 01 0" on Form 8853.`
- c. **Hover text on every return form box.** The previews set `title = field.tooltip || field.label || field.name` (`forms/form-tax-return-1040.component.html:56,67`, `components/pure-pdf-preview.component.ts:485`; 87 template spots). In the elements files the tooltip is the name with spaces for **9,930 of 10,492** boxes, so the user hovers and reads "Header 1099k Personal Or Error Amount", "Taxpayer Ssn", or, for Form 8828 and 8615, "Page1 0 F1 22 0".
- d. **Exported / printed PDFs.** The `*_semantic_labels.pdf` templates carry the same generated tooltips; where an export keeps the form fields, a screen reader or a hover in the PDF reader speaks them. there are 35 `flatten()` calls in the UI source, so many exports drop them - not verified form by form.
- e. **Error messages.** `microservices/personal/PayloadCoercion.java:132`: `Field '<key>' must be ISO yyyy-MM-dd.` - the raw key (`fiscalYearBegin`, or `prior2024...`) inside a message that can reach the screen.
- f. **Issue list fallback.** `forms/form-your-checklist.component.ts:178` shows `m.flag.message || m.flag.code`; a flag without a message shows its code. There are 938 codes; 195 are negatives (`FORM_1099C_FORECLOSURE_NO_SALE_ENTERED`), 138 carry a line number (`LINE_12F_SPOUSE_ITEMIZES`), and `W2_BOX7_TIPS_WITHOUT_CODE_TP` ends in `TP` (a Form W-2 box 12 code) while the database uses `tp_` to mean taxpayer.
- g. **"Show all fields".** `form-tax-return-1040.component.html:82` and `form-tax-return-8839.component.ts:202` print `field.name` over each box. Already marked as debug-only by the owner; it is also the easiest place to see every bad name at once.
- h. **E-file readiness.** `db_inventory.csv` scores each table by how many columns are line references; an XML mapping has to be written against names, and `line9` / `tp_line24` give it nothing to match. From the mapping plan, not verified against the schema.
- Suggested direction: no visible string is ever derived from an identifier; tooltips come from the printed line text or are omitted; error messages name the question, not the key.

### FN-10 Yes/no fields named as things, as negatives, or with "Flag"
- Screen(s): `yamls/8938-foreign-financial-assets.yaml:75` (`entityInterest`, boolean), `yamls/13a-qualified-business-income-spouse.yaml:26` (`statementASstb`), `yamls/5abc-pension-annuity-income-spouse.yaml:374` (`exception01PublicSafety`), `yamls/identification-taxpayer.yaml:85` (`ssnNotValidForEmployment`), `yamls/4868-extension-of-time-taxpayer.yaml:152` (`outOfCountryFlag`), `entity/SeForm5498.java:148` (`sep_checkbox`).
- Kind: Naming | Severity: Low
- What is there: 1,199 yes/no names outside the PDF maps do not read as a question (no `is` / `has` / `did` / verb); 690 names contain `not` / `no` / `without`; 20 end in `Flag` or `Checkbox`. `entityInterest` reads as an amount of interest.
- Why it hurts: a negative yes/no (`noEarlyDistributionExceptionApplies` = Yes) is read backwards sooner or later; a noun hides the type.
- Suggested direction: `is...` / `has...` / `did...` / `elects...`, stated positively (`isForeignEntityInterest`, `isSpecifiedServiceBusiness`, `isSsnValidForEmployment`, `isOutOfCountry`).
- How many share it: 246 in the YAMLs, 143 in the UI, 463 in the backend, 347 columns.

### FN-11 Short forms, and short forms with two meanings
- Screen(s): `entity/OutForm5329.java:263` (`tp_line24`), `entity/OutSchedule1.java:42,236` (`add_inc_other_gains_losses`, `adj_moving_expenses_armed_forces_14`), `entity/OutForm1040.java:445` (`tac_total_tax_24a`), `yamls/7207-advanced-manufacturing-credit-taxpayer.yaml:52` (`qty5C`), `yamls/farm-income-taxpayer.yaml:56` (`communityPct`), `yamls/8990-business-interest-limitation.yaml:132` (`line25CurrentBizInterestIncome`), `entity/Se1099Misc.java:213` (`ttoc_1`).
- Kind: Naming | Severity: Low
- What is there: 1,530 names with a cryptic clipping (`pct` 167 against `percent` 228 and `percentage` 113; `qty`, `idx`, `biz`, `prev`, `dist`, `corp`, `desc`, `ws`), 722 with a clipping that has two meanings - `amt` has **three** meanings: Alternative Minimum Tax in `amt_disallowed_investment_interest_from_2024` (`PfInvestmentInterestExpense.java:46`), Additional Medicare Tax in `other_amt_wages_line17b_2026` (`OutSchedule2.java:181`), and plain "amount" in 71 other backend names; `st` (state / short-term), `sep` (separate / SEP plan), `se`, `inc`, `cap`, `dep`. 2,652 names use a tax acronym.
- Acceptable (keep): `ssn`, `ein`, `tin`, `itin`, `pin`, `zip`, `id`, `irs`, `ira`, `hsa`, `w2`, `k1`, `fatca`, `cusip`. Acceptable with a glossary entry because the long form would be unreadable: `agi`, `magi`, `qbi`, `amt` (only as Alternative Minimum Tax), `eic`, `ctc`, `rmd`, `nol`, `ptc`. Not acceptable alone: `ubia`, `sstb`, `slcsp`, `qsehra`, `ttoc`, `gbc`, `qaap`, `ftc`, `lihc`, `ecr` - spell them out.
- Suggested direction: a short allowed-words list in the repo; everything else is written in full.
- How many share it: all layers.

### FN-12 Three words for the same person, three for the same unit
- Screen(s): `entity/PfStandardDeductions.java:648` (`medical_dental_expenses_head_share`), `entity/PfEstimatedTaxPayments.java:98` (`joint_payments_your_share_pct`), `entity/OutForm5329.java` (`tp_...` / `sp_...`, 20 columns), `yamls/1g-uncollected-ss-medicare-tax.yaml:28` (`appliesToFiler`), `yamls/13b-additional-deductions-taxpayer.yaml:152` (`vehicleLoanOriginatedByYou`).
- Kind: Consistency | Severity: Low
- What is there (count of names using the word, backend / DB): `taxpayer` 127 / 66, `spouse` 353 / 152, but also `head` 36 / 17, `self` 34 / 13, `you` 64 / 26, `tp` 11 / 10, `sp` 10 / 10, `primary` 7 / 3. Amounts: `Amount` 1,448 backend names, `Total` 442, `Value` 140, `amt` 71; of 2,949 money-typed entity fields only 571 (19%) say `Amount`. Percent: `percent` 98, `pct` 60, `percentage` 60, `rate` 59. Person prefix is sometimes a prefix (`spouseAgi`), sometimes a suffix (`years403bServiceSpouse`, `altCalcFamilySizeTaxpayer`), sometimes absent with `owner_role` deciding.
- Suggested direction: `taxpayer` / `spouse` / `dependent`, always as a prefix; `Amount`, `Percent`, `Count`, `Date`, `Code` as the only unit words.
- How many share it: 339 names with a stray person word outside the PDF maps.

### FN-13 Columns cut off in the middle of a word
- Screen(s): `entity/SeForm4797.java:474` (`partiii_line26f_property_a_section_1250_section_291_amount_corp`), `entity/SeForm8824.java:169` (`partiii_line25a_basis_of_like_kind_section_1250_property_receiv`).
- Kind: Naming | Severity: Low
- What is there: 126 columns are exactly 63 characters - the PostgreSQL limit - and end mid-word (`..._receiv`, `..._amount_corp`, `..._and_2`, `..._or_25`); 93 in `se_form_4797`, 13 in `se_form_8824`, 11 in `se_form_4684`. Their entity fields run to 78 characters (`partiiiLine26dPropertyCSection1250AdditionalDepreciationAfter1969A...`). 277 names outside the PDF maps are over 60 characters.
- Why it hurts: two columns can become identical after the cut; the name restates the whole printed line including its arithmetic (`..._subtract_line26a_from_l`).
- Suggested direction: name the value, not the instruction (`property_a_section_1250_additional_depreciation_amount`), and keep the property letter as a row, not as four copies of each column.
- How many share it: 126 columns in 6 statement tables.

### FN-14 Mixed casing and odd shapes inside one layer
- Screen(s): `yamls/4972-lump-sum-distribution-taxpayer.yaml:115` (`partI_q6_noPriorBeneficiaryElection`), `yamls/1e-childcare-expenses.yaml:442` (`line17SmallerOf15_16`), `yamls/identification-dependent.yaml:87` (`trumpAccount.city`), `Form1099DaMapper.java` (66 snake_case keys among camelCase), `Form1098Mapper.java:104` (`recipientLenderTIN`).
- Kind: Consistency | Severity: Low
- What is there: 543 names break the casing of their own layer and 543 more write an acronym in capitals where the neighbours do not (`TIN` / `Tin`, `SSN` / `Ssn`, `DOB` / `Dob`, `1098T` / `1098t`). PDF maps mix `partII_line3b_...` with `part_ii_line3b_...` and `part2_...` (12,788 names). Statement tables glue the part to its number: `partiii_`, `partb_`, `parti_`.
- Suggested direction: camelCase in YAML / UI / JSON / Java with acronyms as words (`recipientTin`), snake_case in SQL and PDF maps, kebab-case for form ids; no dots or underscores inside a camelCase id.

### FN-15 Counters in names where a list belongs
- Screen(s): `form-1099-int.component.ts:65` (`state1`, `state2`), `form-1099-div.component.ts:107` (`stateid1`), `form-1099-nec.component.ts:167` (`payer_state_no_2`), `yamls/8863-education-credits-taxpayer.yaml:216` (`institution2NameLine22`), `entity/PfAdvMfgFacility.java:66` (`qty1_c`, `qty2_d` ...), `entity/PfEstimatedTaxPayments.java` (`installment_3_payment_date`).
- Kind: Naming | Severity: Low
- What is there: 105 names end in a counter and 374 hold a lone letter (`qty5C`, `...PropertyB`). `institution1...` / `institution2...` doubles every field of the school.
- Suggested direction: for input data, a repeated group with plain field names (`institutions[1].name`). Statement and return **layout stays as printed**; only the stored shape changes.

### FN-16 Same name, different kind of value
- Screen(s): `basisReportedToIrs` is yes/no in `entity/Se1099B.java` and text in `entity/PfCapitalGainLossTransaction.java`; `vehicleYear` is a number in `CleanCarCreditMapper` and text in `entity/Se1098C.java`; `Form4868.line8` (yes/no) beside `line4`-`line7` (amounts).
- Kind: Consistency | Severity: Low
- What is there: 16 names found with two kinds of value. Small, but each one is a conversion bug waiting at a join.
- Suggested direction: one name = one meaning and one type; the lint can hold a table of name -> type.

---

## 60 concrete names with a proposed semantic name

Naming suggestions only (taken from the visible label or the printed line text); verify each against the 2026 form.

| # | Layer | Where | Name today | Label / line text seen | Proposed name |
|---:|---|---|---|---|---|
| 1 | UI | `form-1099-int.component.ts:51` | `box1` | "1 Interest income" | `interestIncomeAmount` |
| 2 | UI | `form-1099-int.component.ts:58` | `box8` | "8 Tax-exempt interest" | `taxExemptInterestAmount` |
| 3 | UI | `form-1099-int.component.ts:65` | `state1` | "15 State" (first row) | `stateRows[0].stateCode` |
| 4 | UI | `form-w-2.component.ts:62` | `box1` | W-2 box 1 | `wagesTipsOtherCompensationAmount` |
| 5 | UI | `form-w-2.component.ts:150` | `box12a_code` | W-2 box 12a code | `box12Items[0].code` (box has no caption of its own - number may stay) |
| 6 | UI | `form-w-2.component.ts:224` | `box15_eid_1` | "Employer's state ID number" | `stateRows[0].employerStateIdNumber` |
| 7 | UI | `form-1099-nec.component.ts:167` | `payer_state_no_2` | "Payer's state no." (second row) | `stateRows[1].payerStateIdNumber` |
| 8 | UI | `form-1099-div.component.ts:107` | `stateid1` | "State identification no." | `stateRows[0].payerStateIdNumber` |
| 9 | UI | `form-1098.component.ts:71` | `box8` | "8 Address or description of property securing mortgage" | `propertySecuringMortgageDescription` (the backend's name) |
| 10 | UI | `form-5498.component.ts:179` | `box13c` | 5498 box 13c "Code" | `postponedContributionCode` |
| 11 | UI | `form-1099-k.component.ts:125` | `box5e` | 1099-K box 5e "May" | `grossPaymentsMayAmount` |
| 12 | UI | `capital-statement-configs.ts:4919` | `page1_0_f1_01_0` (Form 8853) | "Page1 0 F1 01 0" | name from the printed line, e.g. `nameShownOnReturn` |
| 13 | YAML | `4136-fuel-tax-credit-taxpayer.yaml:49` | `line` | "The line (1a ... 14b)" | `fuelCreditLineCode` |
| 14 | YAML | `4136-fuel-tax-credit-taxpayer.yaml:72` | `line17` | "Form 4136 line 17 - Schedule 3 line 12" | `totalFuelTaxCreditAmount` |
| 15 | YAML | `7207-advanced-manufacturing-credit-taxpayer.yaml:52` | `qty5C` | "Part II line 5c: units sold" | `unitsSoldCount` inside the component row |
| 16 | YAML | `1e-childcare-expenses.yaml:484` | `line23Line15Minus22` | "Line 23 - Line 15 minus line 22" | `dependentCareBenefitsNetOfBusinessShareAmount` |
| 17 | YAML | `1e-childcare-expenses.yaml:442` | `line17SmallerOf15_16` | "Line 17 - Smaller of lines 15 or 16" | `benefitsLimitedToExpensesAmount` |
| 18 | YAML | `1e-childcare-expenses.yaml:323` | `prior2024Agi` | "2025 adjusted gross income" | `priorYearAgiAmount` |
| 19 | YAML | `1e-childcare-expenses.yaml:267` | `prior2024SpouseOwnEarnedIncome` | "Spouse's 2025 earned income" | `spousePriorYearEarnedIncomeAmount` |
| 20 | YAML | `4972-lump-sum-distribution-taxpayer.yaml:115` | `partI_q6_noPriorBeneficiaryElection` | "...have you ever used Form 4972 for a previous distribution received as a beneficiary...?" | `usedForm4972BeforeAsBeneficiary` |
| 21 | YAML | `4972-lump-sum-distribution-spouse.yaml:225` | `spousePartIII_line29TenYearTax` | "Part III Line 29 - 10-year tax" | `spouseTenYearAveragingTaxAmount` |
| 22 | YAML | `identification-dependent.yaml:87` | `trumpAccount.city` | "Line 5c" | `trumpAccountMailingCity` |
| 23 | YAML | `16-tax-taxpayer.yaml:269` | `schedule2Line17qForm8621Line24Interest` | "Line 19b (2025 17q) - interest from Form 8621, line 24" | `pficDeferredTaxInterestAmount` |
| 24 | YAML | `16-tax-taxpayer.yaml:253` | `schedule2Line17lTrustAccumulationDistributionTax` | "Line 13l (2025 17l) - tax on accumulation distribution of trusts" | `trustAccumulationDistributionTaxAmount` |
| 25 | YAML | `8-other-incomes-spouse.yaml:80` | `repaidUnemploymentOverpaymentIn2025` | "Did spouse repay unemployment compensation in 2026?" | `spouseRepaidUnemploymentInTaxYear` |
| 26 | YAML | `8396-mortgage-interest-credit-spouse.yaml:48` | `carryforward2022From2024Form8396Line16` | "2023 credit (line 16 of the 2025 Form 8396)" | `creditCarryforwardFromThreeYearsPriorAmount` |
| 27 | YAML | `4868-extension-of-time-taxpayer.yaml:152` | `outOfCountryFlag` | Form 4868 line 8 "out of the country" | `isOutOfCountry` |
| 28 | YAML | `4868-extension-of-time-taxpayer.yaml:89` | `estimatedTotalTaxLiability2025` | Form 4868 line 4 | `estimatedTotalTaxLiabilityAmount` |
| 29 | YAML | `farm-income-taxpayer.yaml:56` | `communityPct` | "Community share of this farm (%)" | `communityPropertySharePercent` |
| 30 | YAML | `8938-foreign-financial-assets.yaml:75` | `entityInterest` | "Stock of or an interest in a foreign entity?" | `isForeignEntityInterest` |
| 31 | YAML | `13a-qualified-business-income-spouse.yaml:26` | `statementASstb` | "Specified service trade or business?" | `isSpecifiedServiceBusiness` |
| 32 | YAML | `5abc-pension-annuity-income-spouse.yaml:374` | `exception01PublicSafety` | "Was your spouse a public-safety employee...?" | `spouseWasPublicSafetyEmployee` |
| 33 | YAML | `4abc-ira-income-taxpayer.yaml:365` | `basisPrevFromPriorYear8606Line14` | "Prior-year Form 8606 line 14 basis carryforward" | `priorYearIraBasisCarryforwardAmount` |
| 34 | YAML | `8990-business-interest-limitation.yaml:132` | `line25CurrentBizInterestIncome` | "25 Current year business interest income" | `currentYearBusinessInterestIncomeAmount` |
| 35 | YAML | `1g-uncollected-ss-medicare-tax.yaml:28` | `appliesToFiler` | "Does this form apply to you?" | `taxpayerHasUncollectedSocialSecurityTax` |
| 36 | YAML | `13b-additional-deductions-taxpayer.yaml:152` | `vehicleLoanOriginatedByYou` | "Was the loan taken out by the buyer (in their name)?" | `isVehicleLoanInBuyersName` |
| 37 | YAML | `12abcde-standard-deductions-taxpayer.yaml:220` | `stateLocalEstimatedTaxPaid2025` | "State or local estimated tax payments made during 2026" | `stateLocalEstimatedTaxPaidAmount` |
| 38 | YAML | `identification-taxpayer.yaml:85` | `ssnNotValidForEmployment` | "Does your Social Security card say 'Not valid for employment'?" | `isSsnCardMarkedNotValidForEmployment` (the printed words are themselves negative - keep the quote) |
| 39 | YAML | `2ab-interest-income-taxpayer.yaml:346` | `form8815Line6WsFaceValuePaperEEBondsCashed` | "Face value of paper Series EE bonds cashed" | `paperSeriesEeBondsCashedFaceValueAmount` |
| 40 | YAML | `8863-education-credits-taxpayer.yaml:216` | `institution2NameLine22` | "Name of second school or institution" | `institutions[1].name` |
| 41 | DB | `PfStandardDeductions.java:648` | `medical_dental_expenses_head_share` | taxpayer's share | `taxpayer_medical_dental_expenses_share_amount` |
| 42 | DB | `PfEstimatedTaxPayments.java:98` | `joint_payments_your_share_pct` | share of joint payments | `taxpayer_joint_payments_share_percent` |
| 43 | DB | `PfSavingsCredit.java:78` | `filed_jointly_2023` | filed jointly three years back | `filed_jointly_three_years_prior` |
| 44 | DB | `PfIraIncome.java:256` | `emergency_expense_dist_traditional` | emergency personal expense distribution | `traditional_ira_emergency_expense_distribution_amount` |
| 45 | DB | `PfInvestmentInterestExpense.java:46` | `amt_disallowed_investment_interest_from_2024` | AMT copy of the Form 4952 carryforward | `alternative_minimum_tax_prior_year_disallowed_investment_interest_amount` -> glossary `amt_` allowed: `amt_prior_year_disallowed_investment_interest_amount` |
| 46 | DB | `OutForm5329.java:263` | `tp_line24` | Form 5329 Part IV line 24 (Roth IRA total excess contributions) | `taxpayer_roth_ira_total_excess_contributions_amount` |
| 47 | DB | `OutForm5329.java:207` | `part_i_line3` | Form 5329 line 3 "Amount subject to additional tax" | `early_distributions_subject_to_additional_tax_amount` |
| 48 | DB | `OutSchedule1.java:42` | `add_inc_other_gains_losses` | Schedule 1 "Other gains or (losses)" | `other_gains_or_losses_amount` |
| 49 | DB | `OutSchedule1.java:236` | `adj_moving_expenses_armed_forces_14` | "Moving expenses for members of the Armed Forces" | `armed_forces_moving_expenses_amount` |
| 50 | DB | `OutForm1040.java:445` | `tac_total_tax_24a` | Form 1040 "total tax" | `total_tax_amount` |
| 51 | DB | `OutForm1040.java:355` | `deductions_qbi_13b` | "Qualified business income deduction" | `qualified_business_income_deduction_amount` (the JSON already says `qualifiedBusinessIncomeDeduction`) |
| 52 | DB | `OutForm2441.java:83` | `line14_forfeited_or_carried_to_2025` | 2026 line 14 says carried forward to 2027 | `benefits_forfeited_or_carried_to_next_year_amount` |
| 53 | DB | `OutForm4972.java:140` | `part3_line26_ten_pct_line22` | "Multiply line 22 by 10%" | `one_tenth_of_adjusted_total_taxable_amount` |
| 54 | DB | `OutSchedule2.java:181` | `other_amt_wages_line17b_2026` (entity field `other2026AmtWagesLine17b`) | Additional Medicare Tax on wages ("amt" here is not Alternative Minimum Tax) | `additional_medicare_tax_on_wages_amount` |
| 55 | DB | `Se1099Misc.java:213` | `ttoc_1` | tips occupation code (first) | `tipped_occupation_code` in a row list |
| 56 | DB | `SeForm5498.java:148` | `sep_checkbox` | Form 5498 box 7 "SEP" | `is_sep_ira` |
| 57 | DB | `SeForm4797.java:474` | `partiii_line26f_property_a_section_1250_section_291_amount_corp` | line 26f "Section 291 amount (corporations only)" | `section_291_amount` on a per-property row |
| 58 | JSON | `model/output/Form4868.java:32` | `line8` (Boolean) | Form 4868 line 8 | `isOutOfCountry` |
| 59 | JSON | `model/output/Schedule1A.java:34` | `line13TipsDeduction` | 2026 Schedule 1-A line 15 | `tipsDeductionAmount` |
| 60 | JSON | `model/output/Form8962.java:38` | `line5FederalPovertyLine` | 2026 Form 8962 line 4 | `federalPovertyLineAmount` |
| 61 | JSON | `model/output/Form2210.java:29` | `ninetyPctCurrentYear` | "line 5 x 90%" | `ninetyPercentOfCurrentYearTaxAmount` |
| 62 | JSON | `model/output/Form2210.java:40` | `boxAFullWaiver` | Part II box A | `requestsFullPenaltyWaiver` |
| 63 | JSON | `Form1098Mapper.java:104` | `recipientLenderTIN` | "RECIPIENT'S/LENDER'S TIN" | `recipientLenderTin` |
| 64 | JSON | `AdoptionExpensesMapper.java:102` | entity `employerHasQaap` | qualified adoption assistance program | `employerHasQualifiedAdoptionAssistanceProgram` (use the JSON name everywhere) |
| 65 | JSON | `KiddieIncomeMapper.java:183` | entity `schBFbarRequired` | FBAR requirement (Schedule B Part III) | `hasFbarRequirement` (use the JSON name everywhere) |
| 66 | PDF | `public/irs/f8828_elements.json` p.1 | `page1_0_f1_22_0` | (raw path) | `line<no>_<meaning>` from the printed line |
| 67 | PDF | `public/irs/f172_elements.json` p.1 | `f1_15_0_c3` | (raw path) | same rule |
| 68 | PDF | `public/irs/f8379_elements.json` p.2 | `page2_0_pg2_table_0_body_row_ln18_0_f2_20_0` | Form 8379 line 18 | `line18_<meaning>_<column>` |
| 69 | PDF | `public/irs/fw2_field_map_semantic.csv` | `topmos_subform_0_copy2_0_box14_rea_order_0_f2_22_0` | W-2 copy 2, box 14 | `copy2_box14_other_row1` |
| 70 | PDF | `public/irs/f2210_elements.json` p.3 | `part_i_line5_2_4_q2` | Schedule AI line 5, second period | `schedule_ai_line5_annualization_factor_period2` |

(70 listed; the request asked for 60.) Items 10, 46, 47 and 53 rest on my reading of the form and are the least certain.

---

## Proposed naming convention

Short rules, each testable by a script.

1. **A name says what the value is, in words.** At least one meaning word that is not a position word. Fails: `line9`, `box1`, `field3`, `val`, `f1_01`. Passes: `interestIncomeAmount`.
2. **Structure:** `[person][qualifier...]<thing><unit>` - `spousePriorYearEarnedIncomeAmount`, `taxpayerRothIraExcessContributionsAmount`.
3. **Unit word at the end, from one list:** `Amount` (money), `Percent`, `Count`, `Date`, `Year`, `Code`, `Name`, `Description`, `Number` (an identifier such as an account number), `Text`. No `amt`, `pct`, `qty`, `val`, `Total` as a unit (use `total...Amount`).
4. **Yes/no:** starts with `is`, `has`, `did`, `was`, `elects`, `wants`, `can` and is stated positively. No `not` / `no` / `without`, no `Flag` / `Checkbox` / `Ind`. Exception: a quote of words printed on a document (`isSsnCardMarkedNotValidForEmployment`).
5. **Person:** only `taxpayer`, `spouse`, `dependent`, always first. Never `tp`, `sp`, `head`, `self`, `you`, `your`, `primary`, `filer` (statements may keep the IRS's own party words: payer, recipient, filer, borrower, lender, employer, employee).
6. **No year.** `priorYear`, `taxYear`, `nextYear`, `twoYearsPrior`. A literal year only where the law fixes it (`bornBefore1936`, `pre2018NolAmount`).
7. **Line / box numbers:** not in YAML ids, UI keys, JSON keys, entity fields or columns. They live in exactly one layer - the PDF box map, as `line<no>_<meaning>` - plus the label. Two exceptions: a box the IRS prints with no caption (`box12Items[].code`, W-2 box 14) and a reference to another form's line that is itself the meaning (`priorYearForm8606Line14BasisAmount` only if no words exist for it).
8. **Whole words.** Allowed short forms are a list kept in the repo: `ssn ein tin itin pin zip id irs ira hsa w2 k1 fatca cusip` and, with a glossary line, `agi magi qbi amt(=alternative minimum tax only) eic ctc rmd nol ptc`. Everything else is spelled out.
9. **Casing:** camelCase in YAML, UI, JSON and Java, acronyms as words (`recipientTin`, `form1098t...`); snake_case in SQL and PDF maps; kebab-case for form ids; UPPER_SNAKE for issue codes. No dots, no underscores in camelCase.
10. **Repeats are lists**, not counters: `stateRows[0].stateCode`, not `state1`.
11. **Length:** 60 characters at most in code, and the snake_case form must fit PostgreSQL's 63.
12. **Same name through all layers:** YAML id = UI key = JSON key = entity field; column = that name in snake_case. The mapper may add nothing but a `spouse` prefix on a joint screen.
13. **One name, one meaning, one type** across the whole product.

### How it could be enforced
- **A lint with a ratchet.** The classifier in `fieldnames/common.py` already assigns the classes. Check in today's list of failing names as a baseline; a test fails only when a *new* name breaks a rule or a baseline name is touched without being fixed. The count can only go down.
- **A contract test per mapper** (pure Java, reflection, no Quarkus): every payload key equals an entity field; every entity field's snake_case equals its `@Column`; fail on any pair not in an allow-list. Today that allow-list would hold 827 + 215 pairs.
- **A PDF-map test:** every name in `public/irs/*_elements.json` has a meaning word, no `_dup_`, no `f1_NN`, at most 60 characters; one map per form (today there are four copies that disagree).
- **A no-leak test:** no template binds a key or a field name to visible text or to `title`; `toLabel(key)` style helpers are banned.
- **A glossary file** (allowed short forms, unit words, person words) that the lint reads, so the rule and the code cannot drift.

## Rename impact analysis

What one rename touches:

| Field kind | Layers touched |
|---|---|
| Personal input field | YAML id; UI component (model key, template binding, help key in `data/*-help.ts`); mapper `save` and `load`; entity field + `@Column`; a Liquibase migration (rename column); compute service readers (`TaxReturnComputeService` and helpers read the payload key as a string); MFS scoping (`spouse<Name>` un-prefixing in `MfsFormScoper`); carryforward bridges and their allow-lists; unit tests; e2e seeds; SQA scenario sheets |
| Statement field | UI `pdfRaw` key and model key; the sync code between them; Azure extraction field mapping; statement mapper both directions; entity + column + migration; compute readers; e2e seeds |
| Computed return field | output model field (= JSON key) with getter / setter; output mapper both directions; `out_*` entity + column + migration; the return preview's view interface and its `v['pdf_box'] = form.key` lines; the "fields map built from the finished model"; preview unit tests |
| PDF box name | generator script in `us-tax-be/scripts`; CSV + elements JSON + template PDF (three artifacts, regenerated together); every preview line that writes that box |

Cheap vs risky:

- **Cheap:** PDF box names for forms with a pure-HTML preview (one generator, one consumer); entity-field / column pairs that differ only by truncation or abbreviation (rename the Java field, no SQL); capitals-only JSON differences (`TIN` -> `Tin`) *if* done with the UI in the same commit; YAML ids that no other layer uses (535); anything in `out_*` tables - the data is recomputed, so a column rename loses nothing.
- **Medium:** output JSON keys (FN-4, FN-5) - the compiler finds the Java side, the TypeScript view interfaces find the UI side, and the previews have exact-value tests.
- **Risky:** personal payload keys - they are read **as strings** in the compute service (no compiler help), carried through MFS un-prefixing and 21 carryforward bridges; a missed reader gives a silent zero, not an error (house note: "verify the entry, not the outcome"). Statement `pdfRaw` keys - they are also what the extraction writes and what saved rows hold.
- **Constraint that makes it easier:** not in production (owner 2026-11-14) - no data-copy migrations; a column can be renamed or dropped outright, and saved test data can be discarded.
- **Constraint that must hold:** statement screens and tax return forms keep their **layout** (frozen). Renaming internal names does not move a box, but it must not change what a box shows: after each form, the rendered values (and "Show all fields" while it exists) must be compared before and after.

Suggested order:

1. **Stop the leaks first (no renames):** tooltips from line text not names; no labels or box types derived from keys; error message without the key (FN-9). Real names for Forms 8853 / 8889 (FN-2).
2. **Agree the convention and land the lint with the baseline** - nothing gets worse from this day.
3. **PDF maps:** one copy per form; fix the 20 elements files with positional names, starting with 8828 and 8615 (100% positional).
4. **Output JSON keys with a wrong 2026 line number** (39 pairs; Schedule 1-A first), by removing the number rather than correcting it; then bare `lineN` models (Form 8801, 8912, 4868, 5329).
5. **`out_*` columns** to the same names (free: recomputed).
6. **Years out of personal names** (about 330), together with the columns in `left_alone_columns.csv`.
7. **Mapper mismatches** (827) form by form, with the contract test turned on per mapper as each is cleaned.
8. **Statement `pdfRaw` keys** last and form by form (largest blast radius; subsystem under active work).
9. **YAMLs:** regenerate ids from the cleaned mappers; drop line prefixes from file names.

## Top 10

1. FN-2 - 1,051 labels and help lines read "Page1 0 F1 01 0"; Forms 8853 and 8889 (38 + 27 fields) are reachable and get labels and box types guessed from the key.
2. FN-4 - output JSON keys still say 2025 line numbers after V742 (39 conflicting pairs; `line13TipsDeduction` feeds line 15).
3. FN-9c - hover text on return-form boxes is the field name in 9,930 of 10,492 boxes.
4. FN-1 - 43 statement screens bind `box1` while the backend calls the same value `mortgageInterestReceivedAmount`.
5. FN-3 - 28% of served "semantic" PDF names are raw paths; 39 files more than half; clipped words ("topmos", "rea").
6. FN-6 - 396 names with a year; in the YAMLs 53 of 73 contradict their own label (`prior2024Agi` = 2025 AGI).
7. FN-7 - 827 payload-key / entity-field pairs and 215 entity / column pairs with different names.
8. FN-5 - 187 output JSON keys and 84 columns are a bare `lineN`.
9. FN-8 - 535 YAML ids (11.5%) exist in no other layer; QBI and additional-deductions files carry each other's 2026 line number; two YAML files do not parse.
10. FN-13 - 126 statement columns cut off mid-word at 63 characters.

## Open decisions for the owner (plain words)

1. **May a name ever contain a line or box number?**
   Proposal: only in the PDF box map. Example: today the tips deduction is `line13TipsDeduction` in the data the screen reads and `line15_tips_deduction` in the database, because the IRS moved the line. With the rule it is `tipsDeductionAmount` everywhere and only the box map says "line 15". Changes: nothing visible on Schedule 1-A.
2. **Statement boxes: number or meaning?**
   Example: on Form 1099-INT the box "1 Interest income" is stored by the screen as `box1` and by the server as an interest-income name. Choose one. Proposal: the meaning name. The screen (Form 1099-INT statement) looks exactly the same.
3. **Which short forms are allowed?**
   Example: `agi` and `qbi` are everywhere and well known to the developers; `qaap`, `ttoc`, `sstb` are not. Proposal: a list of about 25 allowed short forms; the rest spelled out (`employerHasQualifiedAdoptionAssistanceProgram`).
4. **Years in names.**
   Example: the childcare screen stores last year's income as `prior2024Agi` although the question now asks for 2025. Proposal: `priorYearAgiAmount`, and never a year again except where the law names one ("born before 1936"). Affects the input screens Childcare expenses, Adoption, Savings credit, Mortgage interest credit, Extension of time, Other incomes, IRA income, Form 8853.
5. **Repeated things: numbered names or a list?**
   Example: the education screen has `institution1Name`, `institution2Name`. A list (`institutions`) is cleaner but is a bigger change to the Education credits input screen's saved data than a plain rename. Proposal: lists for input screens when that screen is next reworked; leave statements as printed.
6. **Are the YAML files still the specification?**
   Example: `5695-energy-credit-spouse.yaml` lists 96 fields; 55 exist nowhere in the program. Either they are regenerated from the code and then checked automatically, or they are marked "reference only".
7. **How strict should the check be on day one?**
   Example: about 17,600 of 43,000 names (outside the PDF maps) fail at least one rule today. Proposal: accept today's list as a baseline and fail the build only for *new* bad names; fix old ones form by form in the order above.
8. **PDF map copies.**
   Example: the W-2 map has 272 names in one folder and 568 in another. Proposal: one generated copy per form (`us-tax-ui/public/irs`), the others deleted or generated from it.

## What I did not cover

- Nothing was seen live; no screenshot, no browser, no database query. Column names come from the entity `@Column` annotations (353 tables), not from replaying the 737 Liquibase files; the 9 tables with no entity (JDBC / trigger only) are not in the inventory.
- UI personal screens bind many fields dynamically (`m[key]`, `model[f.key]`: 796 of 3,214 `ngModel` bindings). Their names were picked up from config `key:` lists and interfaces where present; names built at run time (`k('ExtensionFilingMethod')` prefixes aside) can be missed. UI folders outside `forms/` and `data/` (shell, auth, account, payment, support, admin) were not swept.
- `TaxReturnComputeService` and its helpers (internal variable names, string keys read from payloads, the "fields" maps built for previews such as `scheduleAiFields`) were not inventoried; they are the main hidden cost of a rename.
- Whether each PDF box name carries the **right 2026 line** was not checked box by box - only clipped / positional / duplicate names were counted. The `pdfs/2026/crosswalk` files (131) were not analysed.
- Whether the YAML file prefixes other than 13a / 13b (for example `27a-`, `31-`) match the 2026 form was not checked.
- Spelling was checked only by nearness to frequent words; 4 clipped words were confirmed (`amoun`, `applicabl`, `depreciatio`, `receiv` / `disast`), no dictionary was used, so real misspellings may remain. `payor` (3) beside `payer` (528) is the one inconsistent spelling noticed.
- The type-based classes (yes/no as a noun, unit missing) exist only where a type is known (YAML, entities, output model); UI keys and PDF names have none.
- e2e seeds, Java tests and the SQA scenario sheets were not counted for the impact analysis; the MeF XML schema was not read.
- The classifier is a word-list heuristic: `line_ref` and `abbreviation` are reliable; `boolean_as_noun`, `single_letter` and `person_word_drift` carry some false positives (spot checks suggest roughly one in five to ten). Treat the counts as sizes, not as an exact to-do list.
