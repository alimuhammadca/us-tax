# Schedule 3 Part I - flowchart (as the code does it)

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/forms/schedule-3.md`. Code details and deviations: `C:/us-tax/knowledge_2026/forms/schedule-3.md`.

The order in which `prepare` applies the credits (each limit subtracts the ones before it). Part II comes with step 37.

```mermaid
flowchart TD
    S([Line 18 final]) --> L1[["1: Form 1116 - election limit D26-1116-1"]]:::warn
    L1 --> L6L["6l: negative Form 8978 (set early, capped at the end)"]
    L6L --> L2[["2: Form 2441 - limit: 1, 6l"]]
    L2 --> L6D[["6d: Schedule R"]]
    L6D --> L3[["3: Form 8863 - limit: 1, 2, 6d, 6l - D26-8863-1"]]:::warn
    L3 --> L4[["4: Form 8880 - limit: 1-3, 6d, 6l"]]
    L4 --> L5A[["5a first pass: Form 5695"]]
    L5A --> L6F[["6f / 6m: Form 8936 - limit uses 6i not 6l, D26-8936-1"]]:::warn
    L6F --> CTC[["Form 1040 line 19: Schedule 8812"]]
    CTC --> L6G[["6g: Form 8396"]]
    L6G --> L6C[["6c: Form 8839"]]
    L6C --> L6H[["6h: Form 8859"]]
    L6H --> L5F[["5a final: Form 5695"]]
    L5F --> FB["Schedule 8812 Worksheet B feedback"]
    FB --> L6I[["6i: Form 8834"]]
    L6I --> L6J[["6j: Form 8911"]]
    L6J --> L6A[["6a: Form 3800"]]
    L6A --> L6B[["6b: Form 8801"]]
    L6B --> L6K[["6k: Form 8912"]]
    L6K --> CAP["Form 8978 worksheet caps 6l at line 18"]
    CAP --> TOT["Line 7 = 6a-6z; line 8 = 1+2+3+4+5a+5b(null)+7"]
    TOT --> OUT["Form 1040 line 20"]:::output
    classDef input fill:#e3f2fd,stroke:#1565c0
    classDef flag fill:#ffebee,stroke:#c62828
    classDef output fill:#e8f5e9,stroke:#2e7d32
    classDef warn fill:#fff3e0,stroke:#e65100
    classDef oos fill:#f5f5f5,stroke:#9e9e9e,stroke-dasharray: 5 5
```

Open: D26-1116-1, D26-8863-1, D26-8936-1 (and D26-8880-1, text).
