# Schedule 3-A (Federal Public Benefit) - flowchart (as the code does it)

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/forms/schedule-3-a.md`. Code details: `C:/us-tax/knowledge_2026/forms/schedule-3-a.md`.

Main code: `Schedule3AFederalPublicBenefit.apply` (`us-tax-be/src/main/java/com/ustax/microservices/Schedule3AFederalPublicBenefit.java:34-71`).

```mermaid
flowchart TD
    C[/"Lines 27a, 28, 29, 30"/]:::input --> T{"Total > 0?"}
    T -->|no| N["No Schedule 3-A"]
    T -->|yes| L5["Line 5 = Form 1040 line 24a (open - D26-32abc-3)"]:::warn
    L5 --> L6["Line 6 = max(0, total - line 5)"]
    Q7[/"Refund screen: wantsFederalPublicBenefit (blank = Yes)"/]:::input --> L7
    L6 --> L7{"Line 7 Yes?"}
    L7 -->|No| B6["Line 32b = line 6 (Part II skipped)"]
    L7 -->|Yes| L8{"Line 8: taxpayer Yes, or joint and spouse Yes?"}
    Q8[/"Identification: usCitizenNationalOrQualifiedAlien"/]:::input --> L8
    L8 -->|Yes| B0["Line 32b = 0"]
    L8 -->|No| B6
    L8 -->|unanswered| FL>SCHEDULE_3A_STATUS_NOT_ANSWERED - figured Yes (D26-32abc-2)]:::flag
    FL --> B0
    B0 --> P["Payments: schedule3A* fields, 32b, 32c"]:::output
    B6 --> P
    P --> NF["No Schedule 3-A form / preview (IRS form not published - D26-sch-3a-1)"]:::oos

    classDef input fill:#e3f2fd,stroke:#1565c0
    classDef output fill:#e8f5e9,stroke:#2e7d32
    classDef flag fill:#ffebee,stroke:#c62828
    classDef warn fill:#fff3e0,stroke:#e65100
    classDef oos fill:#eeeeee,stroke:#757575
```
