# Schedule 3 Part II (lines 9-15) - flowchart (as the code does it)

Tax year 2026. IRS rules: `C:/us-tax/lines_2026/forms/schedule-3-part2.md`. Code details: `C:/us-tax/knowledge_2026/forms/schedule-3-part2.md`.

```mermaid
flowchart TD
    F8962[/"Form 8962 line 26"/]:::input --> L9["Line 9 net PTC"]
    EXT[/"Form 4868 + other extension payment"/]:::input --> L10["Line 10"]
    W2[/"W-2 box 4 + box 14 tier 1, per EIN"/]:::input --> XS["Per person: each employer capped at $11,439;<br/>two or more employers; excess over $11,439"]
    XS --> L11["Line 11"]
    F4136[[Form 4136 line 17]]:::form --> L12["Line 12"]
    F2439[/"Form 2439 box 2 + K-1 code H"/]:::input --> L13A["13a"]
    FIG["Figured: 13b section 1341, 13c Form 3800 col (j), 13e Form 1062 line 14"] --> L14
    TYP[/"Typed: 13d 965 deferral, 13z items"/]:::input --> L14
    L13A --> L14["Line 14 = 13a + 13b + 13c + 13d + 13e + 13z"]
    L9 --> L15["Line 15 = 9 + 10 + 11 + 12 + 14"]
    L10 --> L15
    L11 --> L15
    L12 --> L15
    L14 --> L15
    L15 --> L31[["Form 1040 line 31"]]:::output
    L11 --> S8812[["Schedule 8812 line 24"]]:::form

    classDef input fill:#e3f2fd,stroke:#1565c0
    classDef output fill:#e8f5e9,stroke:#2e7d32
    classDef form fill:#ede7f6,stroke:#5e35b1
```

No deviation.
