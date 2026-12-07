# Schedule 2 Part I - flowchart (as the code does it)

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/forms/schedule-2.md`. Code details: `C:/us-tax/knowledge_2026/forms/schedule-2.md`.
**Part I only** - Part II is added with step 36.

Line 1a comes from Form 8962 line 27, lines 1b / 1c from the clean vehicle repayments, line 2 from Form 6251 line 11. Lines 1d-1f and 1y
are not figured (D26-sch2-2). The totals 1z and 3 are only kept as Form 1040 line 17 (`additionalTaxSchedule2`); Schedule 2 itself never
stores them, so its preview shows them blank (D26-sch2-1).

```mermaid
flowchart TD
    F8962[["Form 8962 line 27"]] --> L1A["Line 1a"]
    CV[["Schedule A (Form 8936) Part I line 4a"]] --> L1BC["Lines 1b / 1c"]
    NS[/"Form 4255, ARPCR, EPE8933, NEPE8933,<br/>EPGEPE, 6418(g)(2)"/]:::oos -.-> L1DY["Lines 1d-1f, 1y - not figured<br/>D26-sch2-2"]:::oos
    L1A & L1BC --> L1Z["Line 1z - not stored on Schedule 2<br/>D26-sch2-1"]:::warn
    F6251[["Form 6251 line 11"]] --> L2["Line 2"]
    L1Z & L2 --> L3["Line 3 - not stored on Schedule 2<br/>D26-sch2-1"]:::warn
    L1A & L1BC & L2 --> T17["Form 1040 line 17<br/>additionalTaxSchedule2 = 1a + 1b + 1c + 2"]:::output

    classDef input fill:#e3f2fd,stroke:#1565c0
    classDef output fill:#e8f5e9,stroke:#2e7d32
    classDef warn fill:#fff3e0,stroke:#e65100
    classDef oos fill:#f5f5f5,stroke:#9e9e9e,stroke-dasharray: 5 5
```

Deviation ids: D26-sch2-1 (fix pending), D26-sch2-2 (not supported).
