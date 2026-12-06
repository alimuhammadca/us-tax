# Schedule C (Form 1040) - flowchart (as the code does it)

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/forms/schedule-c.md`. Code details: `C:/us-tax/knowledge_2026/forms/schedule-c.md`.

Per business on the Business income screen: gross receipts (typed, or the person's statements for a single business, or the
statutory W-2), Part III, line 6, the hobby test, line 13 from matched assets, line 9 at 72.5 / 76 cents, line 16b business share of
vehicle loan interest, other expenses with meals, line 29; then one section 179 limit across businesses and farms, the home office after
the allowed section 179, the wagering cap, the at-risk and passive limits, and line 31. Line 31 goes to Schedule 1 line 3, Schedule SE
(not statutory), QBI and Form 461. The Form 8990 adjustment is added to Schedule 1 line 3 only (D26-sch-c-1) and its line 1 misses line
16b (D26-sch-c-2); screen and help texts still say $600 and "16b" for other interest (D26-sch-c-3).

Main code: `computeScheduleC` (`TaxReturnComputeService.java:25372`), `ScheduleCElections.java`, `StandardMileage.java`,
`ScheduleCFormFields.java`, `Schedule1Computations.java:385-394`.

```mermaid
flowchart TD
    S([Compute return]) --> PRE["ScheduleCElections.apply: section 481a, de minimis items to Part V"]
    BIZ[/"Business income rows, taxpayer; spouse unless MFS"/]:::input --> PRE
    STM[/"1099-NEC box 1, 1099-MISC 5 / 6, 1099-B box 13, 1099-K 1a<br/>less entry-space amount, less Form 8919 firms"/]:::input --> L1
    W2S[/"Statutory W-2 box 1"/]:::input --> L1
    PRE --> L1{"Gross receipts typed?"}
    L1 -->|"blank, statutory"| R1["Line 1 = statutory W-2 box 1"]
    L1 -->|"blank, only business"| R2["Line 1 = statement total"]
    L1 -->|yes| R3["Line 1 typed"]
    R1 & R2 & R3 --> NEC>SCHEDULE_C_1099_NEC_STATEMENT when 1099-NEC above line 1]:::flag
    R1 & R2 & R3 --> P1["Lines 3-7: returns, Part III COGS, line 6 + Form 4797 Part IV"]
    P1 --> HOB{"Operated for profit?"}
    HOB -->|no| L8J["Schedule 1 line 8j"]:::output
    HOB -->|yes| EXP["Line 13 assets or typed; line 9 72.5 / 76 cents + parking, tolls;<br/>line 16b loan x business miles; meals 50 / 80 / 100%; Part V"]
    EXP --> MR>SCHEDULE_C_STANDARD_MILEAGE_NOT_ALLOWED blocks]:::flag
    EXP --> L29["Line 29 before section 179"]
    L29 --> S179[["Section 179 limit, businesses and farms - 4562 chart"]]
    S179 --> HO[["Line 30 home office after allowed 179 - 8829 chart"]]
    HO --> WAG{"Wagering business?"}
    WAG -->|yes| W90["Deductions x 90%, capped at winnings"]
    WAG -->|no| AR
    W90 --> AR["At-risk cap (32b, Form 6198); passive limit if line G No"]
    AR --> L31["Line 31 per business"]
    L31 --> COPY["Schedule C copy per business: attachedForms.scheduleCList"]:::output
    L31 --> SE[["Schedule SE line 2 per person, not statutory"]]:::output
    L31 --> QBI[["QBI component per business"]]:::output
    L31 --> SUM["netProfitLine3 = sum of line 31"]
    F8990[["Form 8990 after Schedule SE; line 1 misses line 16b - D26-sch-c-2"]]:::warn --> ADJ
    SUM --> ADJ["Schedule 1 line 3 = sum + Form 8990 adjustment;<br/>not on Schedule C copy, SE or QBI - D26-sch-c-1"]:::warn
    ADJ --> OUT["schedule1.additionalIncome.businessIncomeLoss"]:::output
    OUT --> F461[["Form 461 / Schedule 1 line 10 / Form 1040 line 8"]]
    BIZ -.-> TXT["Screen and help: $600, other interest labelled 16b - D26-sch-c-3"]:::warn

    classDef input fill:#e3f2fd,stroke:#1565c0
    classDef flag fill:#ffebee,stroke:#c62828
    classDef output fill:#e8f5e9,stroke:#2e7d32
    classDef warn fill:#fff3e0,stroke:#e65100
    classDef oos fill:#f5f5f5,stroke:#9e9e9e,stroke-dasharray: 5 5
```

Deviation ids in the chart: D26-sch-c-1, D26-sch-c-2, D26-sch-c-3 (all fix pending).
