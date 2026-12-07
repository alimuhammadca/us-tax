# Schedule H - flowchart (as the code does it)

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/forms/schedule-h.md`. Code details: `C:/us-tax/knowledge_2026/forms/schedule-h.md`.

Main code: `ScheduleHCompute.compute` (`ScheduleHCompute.java:41`), wiring at `TaxReturnComputeService.java:6700-6733`.

```mermaid
flowchart TD
    S([Household employees screen]) --> E[/"Per employee: cash wages, relationship, under 18, state"/]:::input
    E --> A{"Not family-excluded and<br/>wages at least 3,000?"}
    A -->|yes| P1["Line 1 += min(wages, 184,500); line 3 += wages;<br/>line 5 += wages over 200,000"]
    A -->|no| FU
    P1 --> FU["FUTA wages += min(wages, 7,000) (not spouse / child under 21 / parent)"]
    FU --> L8["2 = 12.4%, 4 = 2.9%, 6 = 0.9%; 8 = 2 + 4 + 6 + 7 (less state disability)"]
    L8 --> Q{"1,000 in a quarter of 2025 or 2026?"}
    Q -->|blank| QF>SCHEDULE_H_FUTA_QUESTION_UNANSWERED]:::flag
    Q -->|no| L26
    Q -->|yes| ST{"One state, paid on time,<br/>all wages taxable, not California?"}
    ST -->|yes| SA["Section A: line 16 = 0.6%"]
    ST -->|no| SB["Section B: 24 = 6.0% - min(19, 5.4%)<br/>Worksheet 1 (late), Worksheet 2 (CA 0.015)"]
    SA --> L26["Line 26 = line 8 + FUTA"]
    SB --> L26
    L26 --> OUT["Schedule 2 line 17a (taxpayer + spouse on MFJ)"]:::output
    classDef input fill:#e3f2fd
    classDef output fill:#e8f5e9
    classDef flag fill:#ffebee
```
