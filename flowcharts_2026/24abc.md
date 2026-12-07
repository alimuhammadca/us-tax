# Form 1040 lines 24a, 24b, 24c - flowchart (as the code does it)

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/24abc.md`. Code details and deviations: `C:/us-tax/knowledge_2026/24abc.md`. Form 1062:
`forms/1062.md`.

`computeLine20ThroughLine24` adds line 22 and line 23 for 24a (zero when not positive), takes Form 1062 line 15 from the line 16 computation
for 24b, and sets 24c = 24a + 24b. Lines 34 / 37 compare line 33 (which includes Schedule 3 line 13e, Form 1062 line 14) with 24c; an
overpayment is refunded even with a section 1062 election (D26-24c-1).

Main code: `computeLine20ThroughLine24` (`TaxReturnComputeService.java:43894`), `computeLine31ThroughLine38` (`:44404`).

```mermaid
flowchart TD
    S([Lines 22 and 23 known]) --> A["24a = line 22 + line 23<br/>ZERO when not positive"]
    L16[["Line 16: Form1062Compute<br/>line 14, line 15 = line 14 / 4"]] --> Q{"Section 1062 election applied?"}
    Q -->|yes| B["24b = Form 1062 line 15"]
    Q -->|no| BN["24b blank"]
    A --> C["24c = 24a + 24b"]
    B --> C
    BN --> C
    L16 --> E13["Schedule 3 line 13e = Form 1062 line 14<br/>-> line 31 -> line 33"]
    C --> CMP{"Line 33 more than 24c?"}
    E13 --> CMP
    CMP -->|yes| R["Line 34 overpaid -> 36, 35a<br/>no hold for the next installment D26-24c-1"]:::warn
    CMP -->|no| O["Line 37 = 24c - 33"]:::output
    classDef output fill:#e8f5e9
    classDef warn fill:#fff3e0
```
