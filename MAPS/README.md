# Kubera plan board

Colours: green = done, yellow = next, grey = planned, not started.
Pages: [Mind map](MINDMAP.md) · [Data flow](DATA_FLOW.md) · [Strategies](strategies/README.md)

```mermaid
flowchart TB
  subgraph P0["Phase 0: foundations and data"]
    T001["T001 project setup"]:::done
    E001["E001 check broker prices"]:::next
    E002["E002 Angel One history"]:::plan
    E003["E003 Sharekhan history"]:::plan
    G1{"G001 data trusted?"}:::plan
    G2{"G002 which source?"}:::plan
    E001 --> G1 --> E002 & E003 --> G2
  end
  subgraph OF["Order flow research S002"]
    E004["E004 what the live feed misses"]:::next
    G3{"G003 feed understood?"}:::plan
    E005["E005 imbalance vs next price"]:::plan
    G4{"G004 build a strategy?"}:::plan
    E004 --> G3 --> E005 --> G4
  end
  subgraph TF["Trend fatigue research S003"]
    E007["E007 future leak test"]:::next
    G5{"G005 code trusted?"}:::plan
    G6{"G006 enough history?"}:::plan
    G7{"G007 beats baselines?"}:::plan
    G8{"G008 pays after costs?"}:::plan
    E007 --> G5 --> G6 --> G7 --> G8
  end
  T001 --> E007
  G8 -- go --> P2
  T001 --> E001
  T001 --> E004
  DC["Data collection plan reviewed"]:::done --> DC1["Collector step 1: frame on made-up data"]:::next
  DC1 --> P1
  CI["Front page and automatic check"]:::done
  G2 --> P1["Phase 1: data pipeline and backtester"]:::plan
  P1 --> P2["Phase 2: build, tune, locked test, walk-forward"]:::plan
  G4 -- go --> P2
  P2 --> P3["Phase 3: paper trading"]:::plan --> P4["Phase 4: small money, then scale"]:::plan
  IDEA["Idea: multi-valve twin (parked)"]:::plan
  classDef done fill:#1a7f37,color:#fff
  classDef next fill:#bf8700,color:#fff
  classDef plan fill:#57606a,color:#fff
```

## How to keep it current
- When a step changes state, change its `:::plan`, `:::next` or `:::done`.
- New work gets a new box. Git history keeps every earlier board.
- `ACTIVE_DOCS/` and `RESEARCH/` stay the source of truth; this board is a picture of them.

Main figure: [Black box](BLACKBOX.md)

Data collection plan: [RESEARCH/data_collection](../RESEARCH/data_collection/README.md)

Parked idea: [multi-valve market twin](strategies/ideas/IDEA_multivalve_twin.md)

Trend fatigue: [plan](../RESEARCH/studies/S003_trend_fatigue/PLAN.md)
