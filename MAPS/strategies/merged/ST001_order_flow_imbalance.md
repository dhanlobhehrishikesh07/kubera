# ST001: order flow imbalance

Stage: idea. Not built or tested. Waits for gate G004.

```mermaid
flowchart LR
  I["Live bid, ask, depth, trades"] --> F["Imbalance of buy and sell quantity"]
  F --> R{"Predicted move larger than costs?"}
  R -- yes --> O["Buy or sell signal with time limit"]
  R -- no --> N["Do nothing"]
  O --> T["Test on unseen days"]
```

- Why it might work: a thin side of the book gives way more easily.
- Risks: fake or cancelled orders, missed packets, costs, speed.
- Pass rule: proposed in E005.

Merged into [ST002](../ST002_black_box_flow.md) on 2026-12-27. Kept for history.
