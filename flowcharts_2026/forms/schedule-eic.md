# Schedule EIC - flowchart (as the code does it)

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/forms/schedule-eic.md`. Code details: `C:/us-tax/knowledge_2026/forms/schedule-eic.md`.

Main code: `ScheduleEicCompute` (`us-tax-be/src/main/java/com/ustax/microservices/ScheduleEicCompute.java`).

```mermaid
flowchart TD
    S([EIC counts the children - note]) --> P{"Line 27a > 0?"}
    P -->|no| NONE["No Schedule EIC"]
    P -->|yes| V{"Any counted child with a valid SSN?"}
    V -->|yes| THREE["Children 1-3: the counted ones"]
    V -->|no| SELF["Self-only EIC: child 1 of those without a valid SSN<br/>(ITIN / ATIN on line 2, else blank)"]
    THREE --> L13["Lines 1-3: name, SSN, year of birth"]
    SELF --> L13
    L13 --> SK{"Born after 2006 and younger than the filer?<br/>(2026 form: after 2007 - D26-sch-eic-1)"}:::warn
    SK -->|yes| L5["Skip 4a / 4b"]
    SK -->|no| L4["4a student under 24 and younger; else 4b disabled"]
    L4 --> L5b["Line 5 relationship; line 6 months (max 12)"]
    L5 --> L5b
    L5b --> OUT[["Schedule EIC preview (attachedForms.scheduleEicList)"]]:::output

    classDef output fill:#e8f5e9,stroke:#2e7d32
    classDef warn fill:#fff3e0,stroke:#e65100
```

Deviations: D26-sch-eic-1, D26-sch-eic-2 (text).
