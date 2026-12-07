# Form 1040 lines 32a-32c - flowchart (as the code does it)

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/32abc.md`. Code details: `C:/us-tax/knowledge_2026/32abc.md`.

Main code: `TaxReturnComputeService.java:44314-44356`, `Schedule3AFederalPublicBenefit.apply`.

```mermaid
flowchart TD
    S([Lines 27a, 28, 29, 30, 31 set]) --> A["32a = 27a + 28 + 29 + 30 + 31"]
    A --> CR{"27a + 28 + 29 + 30 > 0?"}
    CR -->|no| NO3A["No Schedule 3-A: 32b and 32c left blank<br/>(IRS: 32c = 32a - D26-32abc-1)"]:::warn
    CR -->|yes| L5["Line 5 = Form 1040 line 24a<br/>(definition open - D26-32abc-3)"]:::warn
    L5 --> L6["Line 6 = max(0, credits - line 5)"]
    L6 --> L7{"Line 7: wantsFederalPublicBenefit = No?"}
    L7 -->|yes| B6["32b = line 6"]
    L7 -->|no or blank| L8{"Line 8: citizen / national / qualified alien<br/>(joint: either spouse)?"}
    L8 -->|yes| B0["32b = 0"]
    L8 -->|no| B6
    L8 -->|unanswered| UN>SCHEDULE_3A_STATUS_NOT_ANSWERED - figured Yes (D26-32abc-2)]:::flag
    UN --> B0
    B0 --> C["32c = 32a - 32b"]:::output
    B6 --> C
    C --> L33[["Line 33"]]:::output
    NO3A --> L33

    classDef output fill:#e8f5e9,stroke:#2e7d32
    classDef flag fill:#ffebee,stroke:#c62828
    classDef warn fill:#fff3e0,stroke:#e65100
```

Deviations: D26-32abc-1, D26-32abc-2 (owner decision), D26-32abc-3 (open).
