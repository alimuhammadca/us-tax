# Schedule K-1 (Form 1065) - screen slot to saved key (as of 2026-12-06)

The 2025 file recorded the wrong slot -> key map found on 2026-10-26 (D-k1-1065-1): 23 printed rows of boxes 11-21 were saved under
another box's key. It was fixed in V389 (`us-tax-be/src/main/java/com/ustax/microservices/K1Form1065Rows.java`; UI
`us-tax-ui/src/app/forms/form-schedule-k1-1065.component.ts:299-338`). The 2026 Schedule K-1 (Form 1065) (`docs/IRS-Forms/2026/f1065sk1.pdf`,
IRS final) prints the same boxes and rows as 2025, so the map below holds for 2026. Box-by-box destinations: `schedule-k1-1065.md`.

Column 2 (code x310-331, amount x331-446):

| Slot | Printed box / row | Saved key | Read by |
|---|---|---|---|
| f1_49 | 10 amount | `part3Line10NetSection1231GainLoss` | `K1PassThroughAmounts`, `K1Passive1231` |
| f1_50 / f1_51 | 11 row 1 code / amount | `part3Line11Code` / `part3Line11Amount` | `K1CodedItems`, `K1Form1065Rows.BOX11` |
| f1_52 / f1_53 | 11 row 2 | `part3Line11Row2Code` / `part3Line11Row2Amount` | same |
| f1_54 | 12 amount (section 179) | `part3Line12Section179DeductionAmount` | `K1Section179`, `ScheduleEParts` |
| Line13 / f1_55 | 13 row 1 | `part3Line13Row1Code` / `part3Line13Row1Amount` | `K1CodedItems.K1065_BOX13` |
| f1_56 / f1_57 | 13 row 2 | `part3Line13Row2Code` / `part3Line13Row2Amount` | same |
| f1_58 / f1_59 | 13 row 3 | `part3Line13Row3Code` / `part3Line13Row3Amount` | same |

Column 3 (code x446-468, amount x468-574):

| Slot | Printed box / row | Saved key | Read by |
|---|---|---|---|
| Line14 / f1_60 | 14 row 1 | `part3Line14Code` / `part3Line14SelfEmploymentEarningsLossAmount` | `K1Form1065Rows.BOX14` |
| f1_61 / f1_62 | 14 row 2 | `part3Line14Row2Code` / `part3Line14Row2Amount` | same |
| Line15 / f1_63 | 15 row 1 | `part3Line15Row1Code` / `part3Line15Row1Amount` | `K1CodedItems.K1065_BOX15` |
| f1_64 / f1_65 | 15 row 2 | `part3Line15Row2Code` / `part3Line15Row2Amount` | same |
| c1_12 | 16 K-3 attached | `part3Line16ScheduleK3Attached` | stored |
| Line17 / f1_79 | 17 row 1 | `part3Line17Code` / `part3Line17AlternativeMinimumTaxAmtItemsAmount` | `K1Form1065Rows.BOX17` |
| f1_80 / f1_81 | 17 row 2 | `part3Line17Row2Code` / `part3Line17Row2Amount` | same |
| f1_82 / f1_83 | 17 row 3 | `part3Line17Row3Code` / `part3Line17Row3Amount` | same |
| Line18 / f1_84 | 18 row 1 | `part3Line18Row1Code` / `part3Line18Row1Amount` | `K1TaxExemptInterest`, `PartnershipBasisRoll` |
| f1_85 / f1_86 | 18 row 2 | `part3Line18Row2Code` / `part3Line18Row2Amount` | same |
| f1_87 / f1_88 | 18 row 3 | `part3Line18Row3Code` / `part3Line18Row3Amount` | same |
| Line19 / f1_89 | 19 row 1 | `part3Line19Row1Code` / `part3Line19Row1Amount` | **Status 2026-12-07: D26-k1-1065-2: Fixed be b91b7672** (was: `PartnershipBasisRoll` (codes A, C - see D26-k1-1065-2)) |
| f1_90 / f1_91 | 19 row 2 | `part3Line19Row2Code` / `part3Line19Row2Amount` | same |
| Line20 / f1_92 | 20 row 1 | `part3Line20Row1Code` / `part3Line20Row1Amount` | `K1OtherInformation.K1065_BOX20`, `K1QbiInputs` |
| f1_93 / f1_94 | 20 row 2 | `part3Line20Row2Code` / `part3Line20Row2Amount` | same |
| f1_95 / f1_96 | 20 row 3 | `part3Line20Row3Code` / `part3Line20Row3Amount` | same |
| f1_97 / f1_98 | 20 row 4 | `part3Line20Row4Code` / `part3Line20Row4Amount` | same |
| f1_66 | 21 amount | `part3Line21Row1Amount` | Form 1116 notice only |

Keys still in the mapper but not on any slot (legacy, read only for old rows): `part3Line12Code`, `part3Line13Row4Code/Amount`,
`part3Line15Row3*`, `part3Line19Row3*`, `part3Line21Row1Code`, `part3Line21Row2Amount` (`K1CodedItems` reads box 13 rows 1-4 and box 15
rows 1-3; `Form1116Inputs` adds `part3Line21Row2Amount`). No difference from the 2026 form.
