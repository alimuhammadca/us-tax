# Schedule B (Form 1040) - flowchart (as the code does it)

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/forms/schedule-b.md`. Code details: `C:/us-tax/knowledge_2026/forms/schedule-b.md`.

The amounts come from the line 2b and 3b computation (`computeInterestIncome`; see the 2b chart). Part I lists seller-financed rows
first, then each person's statements at their full amount, hand-entered interest and the K-1 items; the premium, nominee and other
reductions follow a subtotal under the IRS names (the taxable Form 1099-OID box 10 premium as an ABP Adjustment against box 2,
D26-2b-1 fixed). Line 3 is the Form 8815 exclusion applied on the second compute pass. Schedule B is built only when one of the IRS
conditions holds. Part III is read from the Interest income screen (the spouse's on a separate return, the Kiddie screen on a
dependent's return) and from Form 8938's foreign accounts; a required but blank answer blocks. On a joint return the questions ask
only about "you" (D26-sch-b-1, owner decision).

Main code: `computeInterestIncome` (`TaxReturnComputeService.java:17663`, triggers `:17871-17885`), `buildScheduleB`
(`TaxReturnComputeService.java:33856`), `ScheduleBPartIII.java`.

```mermaid
flowchart TD
    S([Compute return]) --> L2B[["Line 2b computation - 2b chart"]]
    S --> L3B[["Line 3b computation"]]
    L2B --> ITEMS["Part I items: seller-financed first; each statement at its full amount;<br/>hand-entered interest; tax credit bond credit; K-1 and market discount items"]
    ITEMS --> RED["Subtotal, then Nominee Distribution, Accrued Interest,<br/>OID Adjustment, ABP Adjustment - box 10 against box 2, D26-2b-1 fixed"]
    RED --> LINE2["Line 2 = interest before the exclusion"]
    F8815[["Form 8815 line 14, second pass"]] --> LINE3["Line 3"]
    LINE2 & LINE3 --> LINE4["Line 4 = line 2 - line 3, floor 0 = Form 1040 line 2b"]
    L3B --> DIV["Part II items per payer; nominee under a subtotal"]
    DIV --> LINE6["Line 6 = Form 1040 line 3b"]
    IF[/"Interest income screen: foreign account, FBAR question, countries, foreign trust"/]:::input --> P3["ScheduleBPartIII.resolve: unasked = blank, shown and unticked = No"]
    F8938[/"Form 8938 foreign deposit or custodial accounts"/]:::input --> P3
    P3 --> JOINT["Joint return: asks about you only - D26-sch-b-1, owner decision"]:::warn
    LINE4 & LINE6 & P3 --> REQ{"Line 2b or 3b over 1,500, nominee, accrued, premium row or question,<br/>Form 8815, seller-financed, savings bond reported before,<br/>frozen deposit, 1278b, foreign account or trust?"}
    REQ -->|no| NONE(["No Schedule B"])
    REQ -->|yes| BUILD["buildScheduleB: header, items, lines 2, 3, 4, 6, Part III"]
    BUILD --> UNANS{"Part III required<br/>and a question blank?"}
    UNANS -->|yes| UF>SCHEDULE_B_PART_III_UNANSWERED blocks]:::flag
    BUILD --> L7B["Line 7b countries when the FBAR question is Yes"]
    BUILD --> OUT["scheduleB / out_schedule_b + item tables"]:::output
    OUT --> PREV["Preview: 14 and 15 rows; the rest share the last row with their total"]:::output
    ITEMS -.-> SELLF>SELLER_FINANCED_LOAN_MISSING_REQUIRED_FIELDS blocks]:::flag

    classDef input fill:#e3f2fd,stroke:#1565c0
    classDef flag fill:#ffebee,stroke:#c62828
    classDef output fill:#e8f5e9,stroke:#2e7d32
    classDef warn fill:#fff3e0,stroke:#e65100
    classDef oos fill:#f5f5f5,stroke:#9e9e9e,stroke-dasharray: 5 5
```

Deviation ids in the chart: D26-2b-1 (fixed in this step), D26-sch-b-1 (owner decision, outstanding 76 / Q76).
