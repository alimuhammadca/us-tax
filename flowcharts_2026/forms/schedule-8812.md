# Schedule 8812 - flowchart (as the code does it)

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/forms/schedule-8812.md`. Code details and deviations: `C:/us-tax/knowledge_2026/forms/schedule-8812.md`.

Part I as in `flowcharts_2026/19.md`; Part II summarised (analysed with line 28).

```mermaid
flowchart TD
    S([computeSchedule8812]) --> P1[["Part I lines 1-14 (see 19.md)"]]
    P1 --> PRE{"CTC child, no Form 2555, filer SSN valid?"}
    PRE -->|no| Z["Line 27 = 0"]
    PRE -->|yes| L16["16a = 12 - 14; 16b = 1,700 x children; 17 = min"]
    L16 --> L18[/"18a = line 1z (no community property) + code Q + SE - half SE tax - waiver"/]:::input
    L18 --> L20["19 / 20 = 15% over 2,500"]
    L20 --> R1{"16b < 5,100 and not Puerto Rico?"}
    R1 -->|yes| M20["method = line 20"]
    R1 -->|no| R2{"line 20 >= line 16b?"}
    R2 -->|yes| M20
    R2 -->|no| P2B["Part II-B lines 21-26 filled - also when 17 <= 20 < 16b, D26-8812-1"]:::warn
    P2B --> M26["method = max(20, 25)"]
    M20 --> L27["27 = min(16a, 16b, method)"]
    M26 --> L27
    L27 --> WB["Worksheet B line 14 = 12 - min(16b, method)"]
    L27 --> O28["Form 1040 line 28"]:::output
    Z --> O28
    WB --> FB[["finalizeSchedule8812ClwB"]]:::output
    classDef input fill:#e3f2fd,stroke:#1565c0
    classDef flag fill:#ffebee,stroke:#c62828
    classDef output fill:#e8f5e9,stroke:#2e7d32
    classDef warn fill:#fff3e0,stroke:#e65100
    classDef oos fill:#f5f5f5,stroke:#9e9e9e,stroke-dasharray: 5 5
```

Open: D26-8812-1 (display); Part I items in 19.md.
