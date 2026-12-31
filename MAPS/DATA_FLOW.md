# How data becomes a decision

Planned design. No product code exists yet. Details of each input and output: `RESEARCH/studies/S002_order_flow_and_price_formation/INPUTS_OUTPUTS.md`.

```mermaid
flowchart LR
  subgraph IN["Inputs"]
    A["Exchange daily files"]
    B["Broker history API"]
    C["Broker live feed"]
    D["News, economy, events"]
  end
  IN --> F["Fetch"] --> CL["Clean and adjust"] --> ST[("Local store")]
  ST --> FE["Features: price, volume, imbalance"]
  FE --> S1["Strategy plug-ins"] --> CO["Combiner"]
  CO --> BT["Backtest with costs"] --> R["Reports and trust score"]
  R -- passes --> PT["Paper trade"] --> LV["Live with safety limits"]
  LV -- "fills and results" --> ST
```

Trend fatigue (S003) is one strategy plug-in: it reads closed candles from the local store. [Spec](../RESEARCH/studies/S003_trend_fatigue/SPEC.md).
