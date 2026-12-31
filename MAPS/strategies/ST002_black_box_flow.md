# ST002: Black Box Flow

Stage: idea. Not built or tested. Figure and attribute list: [BLACKBOX.md](../BLACKBOX.md).

- Idea: learn how input and output effects relate to the next price move, without assuming chart patterns.
- ST001 (order flow imbalance) is one small part of it.
- Upgrade path: add an attribute ID, show it improves results on unseen data, keep it; otherwise mark it dropped.
- Pass rule: to be written before the first test.

## Module 1: order flow imbalance (formerly ST001)
Uses attributes O06 and O07. A thin side of the book may give way more easily. Studied first, in S002 (E004, E005, gate G004).

```mermaid
flowchart LR
  I["Bid, ask, depth, trades"] --> F["Buy against sell quantity"]
  F --> R{"Predicted move larger than costs?"}
  R -- yes --> O["Signal with time limit"]
  R -- no --> N["Do nothing"]
```

Risks: fake or cancelled orders, missed packets, costs, speed.

## Full workflow

```mermaid
flowchart LR
  A["Study inputs and outputs"] --> B["Collect data"] --> C["Build a module"] --> D["Test on unseen days"]
  D -- fails --> A
  D -- passes --> E["Paper trade"] --> F["Small money"] --> G["Scale up"]
```

## Parked idea
[Multi-valve market twin](ideas/IDEA_multivalve_twin.md): a candidate model for the middle of the box.

## Module 2: trend fatigue (planned, study S003)
Warns that a trend is weakening. Old claims are unverified; nothing is built. [Study](../../RESEARCH/studies/S003_trend_fatigue/STUDY.md), [spec](../../RESEARCH/studies/S003_trend_fatigue/SPEC.md), [plan](../../RESEARCH/studies/S003_trend_fatigue/PLAN.md).

```mermaid
flowchart LR
  C["Closed candles"] --> I["Indicators and past-only derivatives"] --> S{"Stall warning?"}
  S -- yes --> W["Warn or no trade"]
  S -- no --> N["Do nothing"]
```
