# Form 1040 lines 27a-27c - flowchart (as the code does it)

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/27abc.md`. Code details: `C:/us-tax/knowledge_2026/27abc.md`.

Main code: `computeLine27aEIC` (`TaxReturnComputeService.java:45501`), `eicTableLookup` (`:45868`); line 27c in the preview
(`form-tax-return-1040.component.ts:1033`).

```mermaid
flowchart TD
    S([EIC inputs worked out - EicInputs.prepare]) --> D1{"Dependent's own return, Form 2555,<br/>NRA off a joint return, qualifying child of another,<br/>ITIN or SSN not valid for work?"}
    D1 -->|yes| NULL["Line 27a blank"]
    D1 -->|no| BAN{"Prior disallowance: ban year still running?<br/>(compares with fixed 2025 - D26-27abc-1)"}:::warn
    BAN -->|yes| NULL
    BAN -->|no| F8862{"Form 8862 needed and not passing?"}
    F8862 -->|yes| NULL
    F8862 -->|no| MFS{"MFS without the separated-spouse exception?"}
    MFS -->|yes| NULL
    MFS -->|no| EI["Earned income = line 1z (+ statutory W-2)<br/>- unchosen Medicaid waiver + elected combat pay<br/>+ net SE earnings - Schedule 1 line 15"]
    EI --> EZ{"Earned income > 0?"}
    EZ -->|no| NULL
    EZ -->|yes| INV{"Investment income > $12,200?"}
    INV -->|yes| NULL
    INV -->|no| KIDS["Count qualifying children (valid SSN for the amount)"]
    KIDS --> ST4{"No child: HOH, age outside 25-64,<br/>can be claimed as a dependent, or main home not in U.S.?"}
    ST4 -->|yes| NULL
    ST4 -->|no| TAB["EIC Table on earned income;<br/>if AGI >= phase-out start, min with table on AGI"]
    TAB --> POS{"Credit > 0?"}
    POS -->|no| NULL
    POS -->|yes| L27A["Line 27a"]:::output
    L27A --> SEIC[["Schedule EIC (with a qualifying child)"]]:::form
    L27A --> S3A[["Schedule 3-A / line 32a"]]:::form
    NULL --> C27["Line 27c checked on every blank 27a<br/>(IRS: only the instructed stops - D26-27abc-2)"]:::warn
    SE[/"Schedule SE clergy (line 2 includes line 1z pay)"/]:::input --> B27["Line 27b box"]:::output

    classDef input fill:#e3f2fd,stroke:#1565c0
    classDef output fill:#e8f5e9,stroke:#2e7d32
    classDef form fill:#ede7f6,stroke:#5e35b1
    classDef warn fill:#fff3e0,stroke:#e65100
```

Deviations: D26-27abc-1 (ban year), D26-27abc-2 (line 27c), D26-27abc-3 (text).
