# Form 1040 lines 25a-25d - flowchart (as the code does it)

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/25abcd.md`. Code details: `C:/us-tax/knowledge_2026/25abcd.md`.

Main code: `computeLine31ThroughLine38` (`TaxReturnComputeService.java:44063`, lines 25a-25d at `:44128-44239`).

```mermaid
flowchart TD
    S([Payments block after lines 20-24]) --> F{"Separate or dependent's own return?"}
    F -->|yes| FL["Keep only this filer's statements<br/>(SSN filters; MFS: drop the other spouse)"]
    F -->|no| ALL["All household statements of the return"]
    FL --> A
    ALL --> A
    W2[/"Form W-2 box 2"/]:::input --> A["25a = W-2 box 2 + Form 4852 line 7e<br/>(chapter 11 estate share moved)"]
    F4852[/"Form 4852 lines 7e / 8f"/]:::input --> A
    A --> B["25b = 1099 box 4 (R, INT, DIV, OID, B, DA, G, MISC, NEC, K, PATR)<br/>+ RRB-1099-R box 9 + SSA-1099 box 6 + RRB-1099 box 10<br/>+ Form 4852 line 8f"]
    N1099[/"Forms 1099 / SSA-1099 / RRB-1099"/]:::input --> B
    B --> C["25c = W-2G box 4 + Form 1042-S box 10<br/>+ K-1 (1041 / 1065 / 1120-S) withholding<br/>+ Form 8959 line 24"]
    OTH[/"W-2G, 1042-S, K-1, Form 8959"/]:::input --> C
    C --> NS["Form 8805 / 8288-A: not supported"]:::oos
    C --> D["25d = 25a + 25b + 25c (blank when 0)"]:::output
    D --> L33[["Line 33 total payments"]]:::output

    classDef input fill:#e3f2fd,stroke:#1565c0
    classDef output fill:#e8f5e9,stroke:#2e7d32
    classDef oos fill:#eeeeee,stroke:#757575
```

No deviation.
