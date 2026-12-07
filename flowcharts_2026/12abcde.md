# Form 1040 lines 12a-12e - flowchart (as the code does it)

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/12abcde.md`. Code details: `C:/us-tax/knowledge_2026/12abcde.md`.

`buildStandardDeductionIndicators` reads the answers (age 65 from the date of birth or the date of death). `computeLine12` sets the
checkboxes 12a-12d, figures the standard deduction (zero with 12b / 12c, the dependent worksheet with 12a, the age / blind chart with
12d boxes, else the base amount), builds Schedule A, adds a net qualified disaster loss to the standard deduction when elected, then
chooses: Itemized, Standard, or Automatic (the larger of standard + line 12f and itemized). The 2026 limit on itemized deductions
(Schedule A line 18) is applied later, after lines 13a / 13b, without choosing again (D26-12abcde-2). The Form 1040 preview prints the
spouse boxes of lines 12a / 12d from the raw answers (D26-12abcde-1).

Main code: `computeLine12` (`TaxReturnComputeService.java:14465`), `computeStandardDeduction` (`:15115`), `chooseDeductionType` (`:15866`),
`ItemizedDeductionLimit.apply` (`TaxReturnComputeService.java:7470`).

```mermaid
flowchart TD
    S([Compute return - AGI final]) --> IND[/"Answers: can be claimed, blind, dual-status,<br/>spouse itemizes, separate-return spouse test;<br/>age 65 from date of birth / death"/]:::input
    IND --> A12["12a = you, or spouse on a joint return"]
    A12 --> B12["12b = separate return and spouse itemizes"]
    B12 --> C12["12c = dual-status alien, not joint"]
    C12 --> D12["12d count: spouse boxes only joint,<br/>or separate with the no-income test"]
    D12 --> Z{"12b or 12c?"}
    Z -->|yes| SD0["Standard deduction = 0"]
    Z -->|no| DEP{"12a checked?"}
    DEP -->|yes| WS["Dependent worksheet:<br/>max(earned + 450 if over 900, 1,350),<br/>capped at base, + boxes x 1,650 / 2,050"]
    DEP -->|no| BOX{"12d boxes > 0?"}
    BOX -->|yes| CH["Chart: base + boxes x 1,650 / 2,050"]
    BOX -->|no| BASE["Base 16,100 / 32,200 / 24,150"]
    SD0 --> SCHA[["Schedule A built<br/>(lines 1-17z)"]]
    WS --> SCHA
    CH --> SCHA
    BASE --> SCHA
    SCHA --> DIS{"Net qualified disaster loss<br/>with the standard deduction?"}
    DIS -->|yes| INC["SD + loss; Schedule A 17b / 17c / 17z only"]
    DIS -->|no| EL
    INC --> EL{"Election"}
    EL -->|Itemized| IT["12e = Schedule A total"]
    EL -->|Standard| ST["12e = standard deduction; 12f allowed"]
    EL -->|Automatic| AU["Larger of SD + 12f and Schedule A total<br/>compared before the line 18 limit"]:::warn
    IT --> LIM["Later: Schedule A line 18 2/37 limit<br/>12e reduced, no new choice - D26-12abcde-2"]:::warn
    AU --> LIM
    ST --> OUT
    LIM --> OUT["form1040.deductions.deductionAmount (12e)<br/>out_form_1040.deductions_amount_12e"]:::output
    OUT --> NEXT[["Line 14 = 12e + 12f + 13a + 13b"]]:::output
    IND --> PRV["Preview 12a / 12d spouse boxes from raw answers<br/>on any filing status - D26-12abcde-1"]:::warn
    IT --> F19["Schedule A line 19 box when itemized < SD"]
    BOX -.-> MFS>MFS_ITEMIZE_MUST_MATCH]:::flag

    classDef input fill:#e3f2fd,stroke:#1565c0
    classDef flag fill:#ffebee,stroke:#c62828
    classDef output fill:#e8f5e9,stroke:#2e7d32
    classDef warn fill:#fff3e0,stroke:#e65100
    classDef oos fill:#f5f5f5,stroke:#9e9e9e,stroke-dasharray: 5 5
```

Deviation ids in the chart: D26-12abcde-1 (preview spouse boxes), D26-12abcde-2 (Automatic choice before the line 18 limit), both fix
pending. D26-12abcde-3 (help texts) is text only and not drawn.
