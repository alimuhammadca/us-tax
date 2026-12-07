# Form 1040 lines 35a-35d - flowchart (as the code does it)

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/35abcd.md`. Code details: `C:/us-tax/knowledge_2026/35abcd.md`.

Line 35a is line 34 less line 36. With no split refund and direct deposit chosen, the routing number, account type and account number
are copied from the Refund and amount owed screen with three blocking checks. A split refund leaves 35b-35d blank and builds Form 8888
after the penalty; the preview checks the 35a box.

Main code: `TaxReturnComputeService.computeLine31ThroughLine38` (refund branch), `EstimatedTaxPenaltyLines.apply`, `computeForm8888`.

```mermaid
flowchart TD
    S([Line 34 > 0]) --> L36[/"Line 36 answer"/]:::input
    L36 --> A["Line 35a = line 34 - line 36 (null when 0)"]
    A --> SPL{"Split refund chosen?"}
    SPL -->|yes| F8888[["Form 8888 after the penalty;<br/>35a box checked on the preview"]]
    SPL -->|no| DD{"Direct deposit chosen?"}
    DD -->|no| CHECK["No account (35b-35d blank)"]
    DD -->|yes| COPY[/"Routing number, Checking / Savings, account number"/]:::input
    COPY --> LEN{"Account over 17 characters?"}
    LEN -->|yes| F1>LINE_35D_ACCOUNT_NUMBER_TOO_LONG blocks]:::flag
    LEN -->|no| CH{"Only 0-9, A-Z, hyphen?"}
    F1 --> CH
    CH -->|no| F2>LINE_35D_ACCOUNT_NUMBER_INVALID_CHARACTERS blocks]:::flag
    CH -->|yes| TRI{"All three filled?"}
    F2 --> TRI
    TRI -->|no| F3>LINE_35BCD_INCOMPLETE_TRIPLE blocks]:::flag
    TRI -->|yes| PEN
    F3 --> PEN
    CHECK --> PEN
    F8888 --> PEN[["Line 38 penalty out of 35a first"]]
    PEN --> OUT["Preview line35a_refund_amount, direct_deposit_*"]:::output
    NOTE["Section 1062 refund note missing D26-35-1"]:::warn -.-> A

    classDef input fill:#e3f2fd,stroke:#1565c0
    classDef flag fill:#ffebee,stroke:#c62828
    classDef output fill:#e8f5e9,stroke:#2e7d32
    classDef warn fill:#fff3e0,stroke:#e65100
```

Deviation ids in the chart: D26-35-1 (text only). The routing-number check runs on the screen, before compute.
