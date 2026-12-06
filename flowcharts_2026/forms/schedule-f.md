# Schedule F - flowchart (as the code does it)

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/forms/schedule-f.md`. Code details: `C:/us-tax/knowledge_2026/forms/schedule-f.md`.

Each farm on the taxpayer's (and, unless MFS, the spouse's) Farm income screen is figured on its own. The person-level 25% conservation
limit is set first - from the farm rows before the statement fill (D26-sch-f-1) and without Form 4797 livestock gains (D26-sch-f-2).
Then blank boxes are filled from Forms 1099-PATR / G / MISC / A, gross income is figured by the cash or accrual method, expenses are
limited (conservation, prepaid supplies), line 14 comes from the depreciable assets with section 179 shared with Schedule C. The
preview copy is noted before the at-risk and passive limits (D26-sch-f-3); then the prior at-risk loss and the box 36b cap apply,
line E "No" farms go through the passive limit, the community split runs, and the total is Schedule 1 line 6. Every farm goes to
Schedule SE and QBI. Advisory texts with fixed years: D26-sch-f-4; line F "$600" text: D26-sch-f-5.

Main code: `ConservationLimit.begin` (`TaxReturnComputeService.java:4697`), `computeFarmIntermediates` (`:26216`), `computeScheduleF`
(`:26307`), `PassiveBusinessLimit.apply` (`PassiveBusinessLimit.java:77`), `Schedule1Computations.java:410`.

```mermaid
flowchart TD
    S([Compute return]) --> IN[/"Farm income screen: farms, Parts I-III, line E, line 36, carryovers"/]:::input
    IN --> CL["Person's 25% conservation base = Schedule F line 9 + Form 4835 line 7<br/>read before the statement fill - D26-sch-f-1"]:::warn
    CL --> LV["No Form 4797 raised draft / breeding / dairy livestock gains in the base - D26-sch-f-2"]:::warn
    LV --> ST[/"Forms 1099-PATR, 1099-G box 7 / 9, 1099-MISC box 9, CCC 1099-A (by TIN)"/]:::input
    ST --> ONE{"Exactly one farm and<br/>the boxes blank?"}
    ONE -->|yes| FILL["Fill 3a/3b, 4a/4b, 6a/6b, 5b<br/>(38a/38b, 39a/39b, 41, 40b accrual)"]
    ONE -->|no| ADV>SCHEDULE_F_STATEMENTS_SEVERAL_FARMS / STATEMENT_DIFFERS]:::flag
    FILL & ADV --> TX["Blank taxable box = total (less crop deferral);<br/>line 6b capped at 6a - deferred"]
    TX --> M{"Accounting method?"}
    M -->|cash| C9["Line 9 = 1c + 2 + 3b + 4b + 5a + 5c + 6b + 6d + 7 + 8"]
    M -->|accrual| A9["Line 9 = line 44 - (45 + 46 - 48)"]
    C9 & A9 --> REC["+ Form 4797 Part IV recapture as line 8"]
    REC --> EXP["Expenses lines 10-32f incl. 21b vehicle loan;<br/>263A / hedging as negative"]
    EXP --> CONS["Line 12 = typed + carryover, limited to 25% of the person's base;<br/>excess carried"]
    CONS --> PRE["Prepaid supplies over 50% of other expenses added back, carried"]
    PRE --> DEP["Line 14 = asset bonus + MACRS (else typed); section 179 shared with Schedule C"]
    DEP --> NET["Line 34 net = line 9 - line 33"]
    NET --> PRV["Preview copy noted here: line 34 before at-risk and passive limits - D26-sch-f-3"]:::warn
    NET --> AR{"Prior at-risk loss or<br/>box 36b loss over amount at risk?"}
    AR -->|yes| CAP[["Form 6198: subtract prior loss, cap the loss, suspend the excess"]]
    AR -->|no| SE
    CAP --> SE["Schedule SE base (every farm, QJV by share), QBI component"]
    SE --> PAS{"Line E No?"}
    PAS -->|yes| P8582[["PassiveBusinessLimit: loss + prior PAL up to passive income;<br/>rest added back and carried"]]
    PAS -->|no| CP
    P8582 --> PF>PASSIVE_BUSINESS_LOSS_SUSPENDED - text says 2026: D26-sch-f-4]:::flag
    P8582 --> CP["Community-property MFS split"]
    CP --> L6["Schedule 1 line 6 = sum of farms"]:::output
    L6 --> NEXT[["Form 1040 line 8; Form 461; Form 2210-F; EIC via the SE merge"]]:::output
    IN --> TXT["Line F asks about $600 - 2026 is $2,000: D26-sch-f-5"]:::warn

    classDef input fill:#e3f2fd,stroke:#1565c0
    classDef flag fill:#ffebee,stroke:#c62828
    classDef output fill:#e8f5e9,stroke:#2e7d32
    classDef warn fill:#fff3e0,stroke:#e65100
    classDef oos fill:#f5f5f5,stroke:#9e9e9e,stroke-dasharray: 5 5
```

Deviation ids in the chart: D26-sch-f-1 ... D26-sch-f-5 (all "Deviation - fix pending"; findings
`C:/us-tax/lines_2026/_findings/step28b_8-sch1-4to7.md`).
