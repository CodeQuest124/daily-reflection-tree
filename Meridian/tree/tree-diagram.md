# Tree Diagram — Daily Reflection Tree

```mermaid
flowchart TD
    START([START\nAuto-advance])
    A0_OPEN[A0_OPEN\nOne-word day label\n5 options]
    A1_Q1[A1_Q1\nWhy the day went this way\n4 options]
    A1_Q2[A1_Q2\nWhat you did at hardest moment\n4 options]
    A1_DECISION{A1_DECISION\naxis1 dominant?}
    A1_REFLECT_INT[A1_REFLECT_INT\nReflection: navigator]
    A1_REFLECT_EXT[A1_REFLECT_EXT\nReflection: outward pull]
    BRIDGE_1_2([BRIDGE_1_2\nAuto-advance])
    A2_Q1[A2_Q1\nShape of the day: give or receive\n4 options]
    A2_Q2[A2_Q2\nInterpreting what didn't go as deserved\n4 options]
    A2_Q3[A2_Q3\nDid you do something just for someone else?\n4 options]
    A2_DECISION{A2_DECISION\naxis2 dominant?}
    A2_REFLECT_CON[A2_REFLECT_CON\nReflection: contribution]
    A2_REFLECT_ENT[A2_REFLECT_ENT\nReflection: tracking credit]
    BRIDGE_2_3([BRIDGE_2_3\nAuto-advance])
    A3_Q1[A3_Q1\nWho was in your field of vision\n4 options]
    A3_Q2[A3_Q2\nSomething that benefited no one but the work\n4 options]
    A3_Q3[A3_Q3\nMost meaningful thing today\n5 options]
    A3_DECISION{A3_DECISION\naxis3 dominant?}
    A3_REFLECT_OTHER[A3_REFLECT_OTHER\nReflection: attention beyond self]
    A3_REFLECT_SELF[A3_REFLECT_SELF\nReflection: self-referential frame]
    SUMMARY_DECISION{SUMMARY_DECISION\n3-axis routing}
    SUMMARY_VVA[SUMMARY_VVA\ninternal + contribution + other]
    SUMMARY_VVS[SUMMARY_VVS\ninternal + contribution + self]
    SUMMARY_VEA[SUMMARY_VEA\ninternal + entitlement + other]
    SUMMARY_VES[SUMMARY_VES\ninternal + entitlement + self]
    SUMMARY_XCA[SUMMARY_XCA\nexternal + contribution + other]
    SUMMARY_XCS[SUMMARY_XCS\nexternal + contribution + self]
    SUMMARY_XEA[SUMMARY_XEA\nexternal + entitlement + other]
    SUMMARY_XES[SUMMARY_XES\nexternal + entitlement + self]
    END([END\nAuto-advance])

    START --> A0_OPEN
    A0_OPEN --> A1_Q1
    A1_Q1 --> A1_Q2
    A1_Q2 --> A1_DECISION

    A1_DECISION -->|internal dominant| A1_REFLECT_INT
    A1_DECISION -->|external dominant| A1_REFLECT_EXT

    A1_REFLECT_INT --> BRIDGE_1_2
    A1_REFLECT_EXT --> BRIDGE_1_2

    BRIDGE_1_2 --> A2_Q1
    A2_Q1 --> A2_Q2
    A2_Q2 --> A2_Q3
    A2_Q3 --> A2_DECISION

    A2_DECISION -->|contribution dominant| A2_REFLECT_CON
    A2_DECISION -->|entitlement dominant| A2_REFLECT_ENT

    A2_REFLECT_CON --> BRIDGE_2_3
    A2_REFLECT_ENT --> BRIDGE_2_3

    BRIDGE_2_3 --> A3_Q1
    A3_Q1 --> A3_Q2
    A3_Q2 --> A3_Q3
    A3_Q3 --> A3_DECISION

    A3_DECISION -->|other dominant| A3_REFLECT_OTHER
    A3_DECISION -->|self dominant| A3_REFLECT_SELF

    A3_REFLECT_OTHER --> SUMMARY_DECISION
    A3_REFLECT_SELF --> SUMMARY_DECISION

    SUMMARY_DECISION -->|int+con+other| SUMMARY_VVA
    SUMMARY_DECISION -->|int+con+self| SUMMARY_VVS
    SUMMARY_DECISION -->|int+ent+other| SUMMARY_VEA
    SUMMARY_DECISION -->|int+ent+self| SUMMARY_VES
    SUMMARY_DECISION -->|ext+con+other| SUMMARY_XCA
    SUMMARY_DECISION -->|ext+con+self| SUMMARY_XCS
    SUMMARY_DECISION -->|ext+ent+other| SUMMARY_XEA
    SUMMARY_DECISION -->|ext+ent+self| SUMMARY_XES

    SUMMARY_VVA --> END
    SUMMARY_VVS --> END
    SUMMARY_VEA --> END
    SUMMARY_VES --> END
    SUMMARY_XCA --> END
    SUMMARY_XCS --> END
    SUMMARY_XEA --> END
    SUMMARY_XES --> END

    style START fill:#1a1a2e,color:#e0e0e0
    style END fill:#1a1a2e,color:#e0e0e0
    style BRIDGE_1_2 fill:#2d4263,color:#e0e0e0
    style BRIDGE_2_3 fill:#2d4263,color:#e0e0e0
    style A1_DECISION fill:#4a1942,color:#e0e0e0
    style A2_DECISION fill:#4a1942,color:#e0e0e0
    style A3_DECISION fill:#4a1942,color:#e0e0e0
    style SUMMARY_DECISION fill:#4a1942,color:#e0e0e0
    style A1_REFLECT_INT fill:#1b4332,color:#e0e0e0
    style A1_REFLECT_EXT fill:#1b4332,color:#e0e0e0
    style A2_REFLECT_CON fill:#1b4332,color:#e0e0e0
    style A2_REFLECT_ENT fill:#1b4332,color:#e0e0e0
    style A3_REFLECT_OTHER fill:#1b4332,color:#e0e0e0
    style A3_REFLECT_SELF fill:#1b4332,color:#e0e0e0
    style SUMMARY_VVA fill:#264653,color:#e0e0e0
    style SUMMARY_VVS fill:#264653,color:#e0e0e0
    style SUMMARY_VEA fill:#264653,color:#e0e0e0
    style SUMMARY_VES fill:#264653,color:#e0e0e0
    style SUMMARY_XCA fill:#264653,color:#e0e0e0
    style SUMMARY_XCS fill:#264653,color:#e0e0e0
    style SUMMARY_XEA fill:#264653,color:#e0e0e0
    style SUMMARY_XES fill:#264653,color:#e0e0e0
```

## Node Count

| Type | Count |
|------|-------|
| start | 1 |
| question | 7 (A0_OPEN + 2×Axis1 + 3×Axis2 + 3×Axis3 — note: some are combined) |
| decision | 4 |
| reflection | 6 |
| bridge | 2 |
| summary | 8 |
| end | 1 |
| **Total** | **31** |

## Signal Accumulation Map

| Node | Signal Added |
|------|-------------|
| A0_OPEN → stormy/scattered | axis1:external |
| A0_OPEN → steady/focused/mixed | axis1:internal |
| A1_Q1 → my_decisions/mixed_causes | axis1:internal |
| A1_Q1 → others_actions/circumstances | axis1:external |
| A1_Q2 → pushed_through/adapted | axis1:internal |
| A1_Q2 → waited/felt_stuck | axis1:external |
| A2_Q1 → giving/heads_down | axis2:contribution |
| A2_Q1 → receiving/tracking_credit | axis2:entitlement |
| A2_Q2 → unfair_but_moved/just_didnt_click | axis2:contribution |
| A2_Q2 → underrecognized/kept_score | axis2:entitlement |
| A2_Q3 → yes_concrete/maybe_unsure | axis2:contribution |
| A2_Q3 → no_own_list/didnt_occur | axis2:entitlement |
| A3_Q1 → aware_others/shaped_by_other | axis3:other |
| A3_Q1 → own_focus/aware_impact_on_me | axis3:self |
| A3_Q2 → yes_specific/think_so | axis3:other |
| A3_Q2 → probably_not/feels_strange | axis3:self |
| A3_Q3 → for_someone_else/learning/connection | axis3:other |
| A3_Q3 → for_myself/nothing_stood_out | axis3:self |

## Summary Routing Logic

All 8 combinations are mutually exclusive and collectively exhaustive:

```
axis1.dominant  ×  axis2.dominant  ×  axis3.dominant  →  SUMMARY
─────────────────────────────────────────────────────────────────
internal       ×  contribution   ×  other           →  SUMMARY_VVA
internal       ×  contribution   ×  self            →  SUMMARY_VVS
internal       ×  entitlement    ×  other           →  SUMMARY_VEA
internal       ×  entitlement    ×  self            →  SUMMARY_VES
external       ×  contribution   ×  other           →  SUMMARY_XCA
external       ×  contribution   ×  self            →  SUMMARY_XCS
external       ×  entitlement    ×  other           →  SUMMARY_XEA
external       ×  entitlement    ×  self            →  SUMMARY_XES
```
