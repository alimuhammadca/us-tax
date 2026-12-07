# Schedule A (Form 1040) - flowchart (as the code does it, 2026)

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/forms/schedule-a.md`. Code details: `C:/us-tax/knowledge_2026/forms/schedule-a.md`.

`ScheduleAComputations.buildScheduleA` figures each part from Standard or itemized deductions, the statements and the other forms:
medical over 7.5% of line 11b, state and local taxes under the 2026 limit, mortgage interest under the Pub. 936 debt limit plus line 8d
premiums, Form 4952 investment interest, charitable gifts under the percentage limits and the 0.5% floor, Form 4684 casualty losses and
the line 17a-17k items. The total goes to the line 12e choice; the line 18 limit is applied after lines 13a / 13b.

Main code: `ScheduleAComputations.java:129`, `ScheduleALine17.java`, `ItemizedDeductionLimit.java`, `CharitableFloorCarryover.java`.

```mermaid
flowchart TD
    S([computeLine12]) --> MED[/"Medical expenses, mileage x 0.21, reimbursements"/]:::input
    MED --> L4["Line 4 = line 1 - 7.5% x line 11b"]
    MED -.-> MIL["Mileage rate 21 cents - no 2026 IRS text - D26-sch-a-5"]:::warn
    S --> TAX[/"Income or sales tax, real estate, personal property; foreign tax"/]:::input
    TAX --> L5E["Line 5e = min(5d, 40,400 - 30% x (MAGI - 505,000), floor 10,000; half if separate)"]
    S --> INT[/"Form 1098 interest, points, box 5 premiums; Form 4952 line 8"/]:::input
    INT --> L8["8a-8c with the acquisition-debt limit; 8d phase-out over 100,000"]
    INT -.-> B8["Line 8 box (not all used to buy, build, improve)<br/>not asked - D26-sch-a-2"]:::oos
    S --> CH[/"Cash and noncash gifts, Form 8283 list, carryovers"/]:::input
    CH --> LIMS["60% / 50% / 30% / 20% limits, 5-year vintages"]
    LIMS --> FLOOR["0.5% x AGI floor (2026); floor share to carryover<br/>order re-check: outstanding 48"]
    FLOOR --> L15["Lines 13 / 14 / 15"]
    S --> CAS[[Form 4684 line 18 / 15 / Section B]]
    CAS --> L16["Line 16 declared disaster (federal or state); 17b qualified; 17d income property"]
    S --> OTH[/"Gambling losses, other items, educator excess, claim-of-right over 3,000"/]:::input
    OTH --> L17["17a = min(90% x losses, Schedule 1 line 8b); 17b-17k; 17z"]
    OTH -.-> B17["17a box (winnings on Schedule C / E) not asked - D26-sch-a-3"]:::oos
    L4 --> TOT["Total = 4 + 7 + 10 + 15 + 16 + 17z"]
    L5E --> TOT
    L8 --> TOT
    L15 --> TOT
    L16 --> TOT
    L17 --> TOT
    TOT --> CHOICE[["Line 12e choice (knowledge_2026/12abcde.md)"]]
    CHOICE --> L18{"Itemized and line 11b - 13a - 13b<br/>over the 37% bracket start?"}
    L18 -->|yes| CUT["Reduction 2/37 x min(total, excess) - line 18"]:::output
    L18 -->|no| NOCUT["Line 18 = total"]:::output
    CUT --> PRV["Preview line 18 Yes / No from the reduction,<br/>not the 384,350 question - D26-sch-a-1"]:::warn
    NOCUT --> PRV

    classDef input fill:#e3f2fd,stroke:#1565c0
    classDef flag fill:#ffebee,stroke:#c62828
    classDef output fill:#e8f5e9,stroke:#2e7d32
    classDef warn fill:#fff3e0,stroke:#e65100
    classDef oos fill:#f5f5f5,stroke:#9e9e9e,stroke-dasharray: 5 5
```

Deviation ids: D26-sch-a-1 (fix pending), D26-sch-a-2 and -3 (not supported, owner decisions), D26-sch-a-5 (not settled);
D26-sch-a-4 (messages) is text only and not drawn.
