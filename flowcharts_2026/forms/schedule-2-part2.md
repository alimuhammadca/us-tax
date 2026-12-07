# Schedule 2 Part II - flowchart (as the code does it)

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/forms/schedule-2-part2.md`. Code details: `C:/us-tax/knowledge_2026/forms/schedule-2-part2.md`.
The whole Part II path to Form 1040 line 23 is drawn in `C:/us-tax/flowcharts_2026/23.md`; this chart shows the totals.

Main code: `finalizeSchedule2OtherTaxes` (`TaxReturnComputeService.java:39313`).

```mermaid
flowchart TD
    S([Part II fields set]) --> A14["Line 14 = 13a + ... + 13o + 13z<br/>(13z may be negative: Form 8978 ADJ)"]
    S --> SPLIT["Line 5 / 18 from Form 5329; line 11 / 17b from Form 8959<br/>(a total without the split stays on 5 / 17b)"]
    A14 --> L15["Line 15 = 4 + 5 + 6 + 7 + 8 + 9 + 10 + 11 + 14"]
    SPLIT --> L15
    X12["Line 12 shown, not added (no intake D26-23-3)"]:::warn
    S --> L16C["16c = 16a + 16b"]
    SPLIT --> L17D["17d = 17a + 17b + 17c"]
    S --> L19C["19c = 19a + 19b"]
    L16C --> L20["Line 20 = 16c + 17d + 18 + 19c"]
    L17D --> L20
    L19C --> L20
    SPLIT --> L20
    L15 --> L21["Line 21 = 15 + 20"]
    L20 --> L21
    L21 --> P{"above 0?"}
    P -->|yes| OUT["totalOtherTaxes; Form 1040 line 23"]:::output
    P -->|no| NONE["blank"]
    classDef output fill:#e8f5e9
    classDef warn fill:#fff3e0
```
