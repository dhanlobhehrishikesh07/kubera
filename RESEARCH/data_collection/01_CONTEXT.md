# 1. Context model

Rule: if someone else can change it or break it, it is external.

```mermaid
flowchart TB
  subgraph EXT["External"]
    B["Broker APIs"]
    X["NSE and BSE files"]
    R["RBI, MOSPI, SEBI"]
    N["News and world data"]
  end
  S["Settings (owner edits)"]
  subgraph INT["Ours"]
    C["Connectors: one plug-in per source"] --> V["Raw vault: as received, never edited"]
    V --> Q["Quality checks"] --> K["Clean store: one format"]
  end
  EXT --> C
  S --> C
  K --> BT["Research, backtest, live"]
```

## Three project sections
| Section | Data | Rule |
|---|---|---|
| Build | past data from all sources | raw first, then clean |
| Backtest | frozen copy of past data: build, tune, locked test | never changes once frozen |
| Live | live feeds, paper trading first | every packet saved; becomes past data |

## Settings (example)
```yaml
instruments: [RELIANCE, INFY, HDFCBANK]
intervals: [tick, 1m, 1d]
sources: [angel_one, nse_files]
attributes: [O01, O04, O06, O07]
mode: live   # or history
```
A connector declares what it offers. An unsupported request fails with a clear message.
