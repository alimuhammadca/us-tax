# Schedule D (Form 1040) - flowchart (as the code does it)

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/forms/schedule-d.md`. Code details: `C:/us-tax/knowledge_2026/forms/schedule-d.md`.

Built inside the line 7a computation whenever Exception 1 fails. Lines 1a / 8a take the eligible broker rows, lines 1b-3 / 8b-10
the Form 8949 totals by box pair, lines 4 / 5 / 11 / 12 the other forms and K-1s, line 13 the distributions (and Form 8814 line
10), lines 6 / 14 the carryovers. Part III follows the form's skip rules; line 20 turns No with a Form 4952. The QOF question reads
the household lists on a separate return (D26-7a-4); an Ordinary-box loss can land on line 1a / 8a (D26-7a-2).

Main code: `CapitalGainLossComputations.java:353-361`, `:505-525`, `:722-798`; line 20 `TaxReturnComputeService.java:6188`.

```mermaid
flowchart TD
    S([Exception 1 failed]) --> ROWS[["Form 8949 rows - 8949 chart"]]
    ROWS --> EL{"Box A / D / G / J, no code,<br/>no adjustment, no QOF?"}
    EL -->|yes| L1A["Lines 1a / 8a totals<br/>Ordinary-box loss can land here - D26-7a-2"]:::warn
    EL -->|no| L1B["Lines 1b, 2, 3 / 8b, 9, 10<br/>by box pair A+G, B+H, C+I, D+J, E+K, F+L"]
    OTH[/"Forms 6252, 4684, 6781, 8824, 4797, 2439; K-1s"/]:::input --> L4["Lines 4, 5 / 11, 12"]
    DIV[/"1099-DIV box 2a + typed - nominee; Form 8814 line 10"/]:::input --> L13["Line 13"]
    CO[/"Carryovers short / long"/]:::input --> L6["Lines 6 / 14"]
    L1A & L1B & L4 & L13 & L6 --> L7["Line 7 = 1a...5 - 6; line 15 = 8a...13 - 14; line 16 = 7 + 15"]
    L7 --> Q16{"Line 16?"}
    Q16 -->|loss| L21["Line 21 = min of loss and 3,000 / 1,500 MFS; line 22"]
    Q16 -->|zero| L22["Line 22: qualified dividends?"]
    Q16 -->|gain| L17{"Line 17: lines 15 and 16 both gains?"}
    L17 -->|no| L22
    L17 -->|yes| L18["Line 18 = 28% worksheet; line 19 = section 1250 worksheet"]
    L18 --> L20{"Lines 18 and 19 zero<br/>and no Form 4952?"}
    L20 -->|yes| QDCG[["QDCG worksheet - line 16"]]
    L20 -->|no| SDTW[["Schedule D Tax Worksheet - line 16, 2026 thresholds"]]
    L21 --> CARRY["Next-year carryover worksheet, refined with taxable income"]
    L7 --> OUT["Schedule D object - out_schedule_d; Form 1040 line 7a"]:::output
    QOF[/"Code Y row or QOF box on 1099-B / 1099-DA"/]:::input --> QB["Top QOF question Yes<br/>MFS: other spouse's statements read - D26-7a-4"]:::warn

    classDef input fill:#e3f2fd,stroke:#1565c0
    classDef flag fill:#ffebee,stroke:#c62828
    classDef output fill:#e8f5e9,stroke:#2e7d32
    classDef warn fill:#fff3e0,stroke:#e65100
```

Deviation ids in the chart: D26-7a-2, D26-7a-4 (fix pending).
