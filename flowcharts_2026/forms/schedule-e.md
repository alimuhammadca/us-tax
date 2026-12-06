# Schedule E - flowchart (as the code does it)

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/forms/schedule-e.md`. Code details: `C:/us-tax/knowledge_2026/forms/schedule-e.md`.

Each rental or royalty property on the Rental & royalty income screens is figured on its own: the under-15-day home is dropped, the
expense lines 5-19 (with the new 2026 line 13a vehicle loan) and line 18 from the property's depreciation assets give line 21, a loss
is capped at the amount at risk, and the property goes into a pool (nonpassive, portfolio royalty, rental with active participation,
other passive). The pools and the passive K-1s and Form 4835 farm rentals go through Form 8582. Parts II / III have one row per K-1
after the basis limits; Part IV has the REMIC rows; line 41 goes to Schedule 1 line 5. Warnings: line 21 printed before Form 6198
(D26-sch-e-3), line 28 column (b) letter in the wrong box (D26-sch-e-1), no PYA / line 27 / columns (e) (f) (D26-sch-e-2).

Main code: `computeRentalScheduleE` (`TaxReturnComputeService.java:29305`), `ScheduleEParts.output` (`ScheduleEParts.java:213`).

```mermaid
flowchart TD
    S([Compute return]) --> IN[/"Rental & royalty income: properties, expenses, days, participation, at risk"/]:::input
    S --> K1[/"Schedules K-1 (1065, 1120-S, 1041)"/]:::input
    IN --> D15{"Home used as a home<br/>and rented under 15 days?"}
    D15 -->|yes| DROP>RENTAL_UNDER_15_DAYS advisory - not reported]:::flag
    D15 -->|no| EXP["Lines 3-4; lines 5-19 incl. 13a vehicle loan;<br/>line 18 from depreciation assets / depletion"]
    EXP --> L21["Line 21 = income - line 20;<br/>vacation-home limit for a home used personally"]
    L21 --> P21["Printed line 21 is the raw net - D26-sch-e-3"]:::warn
    L21 --> AR{"Loss larger than<br/>amount at risk?"}
    AR -->|yes| CAP[["Form 6198: loss capped, excess carried"]]
    AR -->|no| CLS
    CAP --> CLS{"Royalty, nonpassive,<br/>or passive?"}
    CLS -->|"royalty, no material participation"| PORT["Portfolio - not on Form 8582"]
    CLS -->|"professional + material participation, 280A home"| NP["Nonpassive / not passive"]
    CLS -->|passive| POOL[["Form 8582 pool with Form 4835 and passive K-1s"]]
    K1 --> BAS["Basis limits: partnership, S corporation"]
    BAS --> K1C{"K-1 passive?"}
    K1C -->|yes| POOL
    K1C -->|no| NPK["Nonpassive K-1 income / loss (partnership at-risk cap)"]
    POOL --> L22["Line 22 per property; K-1 passive loss allowed (g)"]
    PORT & NP & L22 --> T26["Lines 23a-26; K-1 royalties as a Part I column"]
    L22 & NPK --> P2["Part II rows 28 (g)-(k), UPE row; Part III rows 33"]
    P2 --> W1["Column (b) P / S in the wrong key - D26-sch-e-1"]:::warn
    P2 --> W2["No line 27, PYA rows, columns (e) / (f) - D26-sch-e-2"]:::warn
    P2 --> L32["Lines 29a-32, 34a-37"]
    IN --> REM["Part IV REMIC: line 39; column (c) floor on line 15"]
    T26 & L32 & REM --> L41["Line 41 = 26 + 32 + 37 + 39 + 40 (Form 4835)"]:::output
    L41 --> S1[["Schedule 1 line 5 -> Form 1040 line 8"]]:::output
    L41 --> L4243["Line 42 farming gross; line 43 professional"]:::output

    classDef input fill:#e3f2fd,stroke:#1565c0
    classDef flag fill:#ffebee,stroke:#c62828
    classDef output fill:#e8f5e9,stroke:#2e7d32
    classDef warn fill:#fff3e0,stroke:#e65100
    classDef oos fill:#f5f5f5,stroke:#9e9e9e,stroke-dasharray: 5 5
```

Deviation ids in the chart: D26-sch-e-1, D26-sch-e-2, D26-sch-e-3 (fix pending); D26-sch-e-4 (help text) is not drawn.
