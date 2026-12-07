# Schedule 1-A - flowchart (as the code does it)

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/forms/schedule-1-a.md`. Code details: `C:/us-tax/knowledge_2026/forms/schedule-1-a.md`.

`computeSchedule1A` (`Schedule1AComputations.java:130`) runs after Form 2555 / 4563 with the statements prepared for 2026 (W-2 code TP /
box 14b, 1099 tip boxes, Form 8919 firms on line 4, code TT / 1099 overtime filling blank typed amounts). Parts II, III and V need MFJ
when married; Part IV does not.

```mermaid
flowchart TD
    S([Compute Schedule 1-A]) --> OPT{"Any part answered or someone 65+?"}
    OPT -->|no| NONE["No Schedule 1-A"]
    OPT -->|yes| MAGI["Part I: MAGI = 11b + Puerto Rico + Form 2555 lines 45, 50 + Form 4563 line 15"]
    MAGI --> MAR{"Married filing separately?"}
    MAR -->|yes| P4
    MAR -->|no| P2
    W2TP[/"W-2 box 12 code TP, box 14b; Form 4137 col (c)"/]:::input --> P2
    T1099[/"1099-NEC 1b, MISC 13a, K 1c; business net income"/]:::input --> P2
    P2["Part II per person (valid SSN, listed occupation, not SSTB):<br/>line 4 rows larger of TP / 4137; line 6 per business limit;<br/>min(total, 25,000) - 100 per full 1,000 over 150k / 300k"] --> P3
    OT[/"W-2 code TT; 1099-NEC 1d, MISC 14 (fill blanks only)"/]:::input --> P3
    TYPED[/"Typed W-2 overtime, or total pay x 0.5 / rate"/]:::input --> P3W["Typed / derived amount wins D26-sch-1a-3"]:::warn
    P3W --> P3
    P3["Part III: min(total, 12,500 / 25,000) - same phase-out"] --> P4
    VEH[/"Vehicles: VIN, date, interest, refinance, Sch C/E/F share, answers"/]:::input --> P4
    P4{"Each vehicle: VIN, after 2024, new / lien / US / APV / personal / own loan?"}
    P4 -->|blank answer or no VIN| BLK>LINE13B_CAR_LOAN_* blocks]:::flag
    P4 -->|a No| DROP>Vehicle dropped, advisory]:::flag
    P4 -->|all Yes| P4C["Part IV: min(sum, 10,000) - 200 per 1,000 or part over 100k / 200k"]
    BLK --> P5
    DROP --> P5
    P4C --> P5["Part V: each person born before 1962-01-02 (or 65 at death), valid SSN, MFJ if married:<br/>6,000 - 6% over 75k / 150k"]
    P5 --> L44["Line 44 = 15 + 27 + 36 + 43"]:::output
    L44 --> F1040[["Form 1040 printed line 13a"]]:::output
    L44 --> PRV["Preview: rows 4a-4e filled; rows 6 / 16 / 18 blank D26-sch-1a-2;<br/>line 28 VIN and boxes blank D26-sch-1a-1"]:::warn

    classDef input fill:#e3f2fd,stroke:#1565c0
    classDef flag fill:#ffebee,stroke:#c62828
    classDef output fill:#e8f5e9,stroke:#2e7d32
    classDef warn fill:#fff3e0,stroke:#e65100
    classDef oos fill:#f5f5f5,stroke:#9e9e9e,stroke-dasharray: 5 5
```

Deviation ids in the chart: D26-sch-1a-1 (line 28 on the preview), D26-sch-1a-2 (rows 6 / 16 / 18), D26-sch-1a-3 (overtime source).
