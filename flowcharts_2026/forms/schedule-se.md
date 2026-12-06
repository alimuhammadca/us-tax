# Schedule SE (Form 1040) - flowchart (as the code does it)

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/forms/schedule-se.md`. Code details: `C:/us-tax/knowledge_2026/forms/schedule-se.md`.

Per person: exempt persons are skipped; the nonfarm base (Schedule C SE net, K-1 box 14 A, clergy, dealer section 1256, territory
income) and the farm base (Schedule F, farm-partnership K-1) are built; CRP (line 1b) and notary fees come off; the optional methods
apply when eligible; the printed lines are rounded; the $400 floor and the church employee track decide whether tax is due; line 10
uses the $184,500 base less line 8d. The only 2026 finding is text (D26-sch-se-1).

Main code: `computeScheduleSE` (`TaxReturnComputeService.java:27825`), `ScheduleSeLine8a.java`, `ReferenceData.java:41-66`.

```mermaid
flowchart TD
    S([Per person]) --> EX{"Form 4029 or totalization exemption?"}
    EX -->|yes| SKIP(["No Schedule SE"])
    EX -->|no| BASE["Line 2: Schedule C SE net - ministerial slice + K-1 14A nonfarm<br/>+ dealer 1256 + territory + foreign government wages<br/>Line 1a: Schedule F + farm K-1 14A"]
    C[[Schedule C netForSe]] --> BASE
    F[[Schedule F net]] --> BASE
    K1[/"K-1 1065 box 14 A / B / C, box 20 AQ"/]:::input --> BASE
    BASE --> CRP{"CRP and receiving SS benefits?"}
    CRP -->|yes| L1B["Line 1b subtracts CRP"]
    CRP -.-> CRPF>SE_CRP_SS_TIMING_UNCONFIRMED / NOT_FOUND]:::flag
    CRP -->|no| NOT
    L1B --> NOT["Less notary fees; + clergy base unless Form 4361"]
    NOT --> OPT{"Optional method elected and eligible?<br/>7,560 / 11,340 / 8,186 / 72.189%, 2-of-3, 5 times"}
    OPT -->|no| REG["Line 4a = line 3 x 92.35% if positive"]
    OPT -->|yes| OPTM["Line 4b = 2/3 gross up to 7,560; nonfarm not below actual"]
    OPT -.-> OPTF>Optional method advisory]:::flag
    REG & OPTM --> L4C{"Line 4c at least 400?"}
    CH[/"Church employee income at least 108.28"/]:::input --> L5["Line 5b = x 92.35%"]
    L4C -->|"no, no church income"| CRP434["434 CRP rule: lines through 4c, no tax"]
    L4C -->|"no, church income"| ZERO["Line 4c = 0"]
    L4C -->|yes| L6
    ZERO --> L6["Line 6 = 4c + 5b"]
    L5 --> L6
    W2[/"W-2 boxes 3 + 7, RRTA tier 1, Form 4852 7b / 7d"/]:::input --> L8["Line 8d = 8a + Form 4137 + Form 8919"]
    L8 --> L9["Line 9 = 184,500 - 8d, floor 0"]
    L6 & L9 --> L10["Line 10 = min of 6, 9 x 12.4%; line 11 = line 6 x 2.9%"]
    L10 --> L12["Line 12 = 10 + 11 -> Schedule 2 line 4"]:::output
    L12 --> L13["Line 13 = 50% -> Schedule 1 line 15"]:::output
    L12 --> OUT["Schedule SE copy per person; Form 8959, EIC, Form 7206"]:::output
    OUT -.-> TXT["Help / javadoc 2025 texts - D26-sch-se-1"]:::warn

    classDef input fill:#e3f2fd,stroke:#1565c0
    classDef flag fill:#ffebee,stroke:#c62828
    classDef output fill:#e8f5e9,stroke:#2e7d32
    classDef warn fill:#fff3e0,stroke:#e65100
    classDef oos fill:#f5f5f5,stroke:#9e9e9e,stroke-dasharray: 5 5
```

Deviation ids in the chart: D26-sch-se-1 (text only).
