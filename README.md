# Kubera

[![check](https://github.com/dhanlobhehrishikesh07/kubera/actions/workflows/check.yml/badge.svg)](https://github.com/dhanlobhehrishikesh07/kubera/actions/workflows/check.yml)

A research project on the Indian stock market (NSE and BSE). Ideas are tested honestly before any real money is used.

**Status (27 December 2026):** planning. The data collection plan is reviewed. **No product code, collected data or results exist yet.**

## Choose your section
1. [For the owner](#1-for-the-owner): where we are and what to do next
2. [For engineers, recruiters and faculty](#2-for-engineers-recruiters-and-faculty): design and research method
3. [For everyone](#3-for-everyone): what we are doing, in everyday words

---

## 1. For the owner

### Where we are
| Item | State |
|---|---|
| Project records, research plans | done |
| Data collection plan | reviewed |
| Collector build step 1 (frame, made-up data, no broker account) | next, waits for your go |
| Experiments E001 to E005 | planned, not built |
| Trend fatigue (S003), added 31 December 2026 | [plan](RESEARCH/studies/S003_trend_fatigue/PLAN.md) written; definitions need your approval |

### Open points
- Exchange timings: [most are proved](RESEARCH/data_collection/evidence/EXCHANGE_TIMINGS.md); older gaps are still unknown.
- The live feed may skip trades (experiment E004 will measure this).
- Whether each broker allows automatic login.

### Start a new assistant session
Paste:
> Continue Kubera: https://github.com/dhanlobhehrishikesh07/kubera. Read RESEARCH/data_collection/HANDOFF.md and README.md first.

### Save changes to GitHub
Extract the zip the assistant gives you, double-click `UPDATE.bat`, wait for SUCCESS. Details: [GitHub updates](GITHUB_UPDATES.md).
Then look for a green tick on GitHub (the automatic check).

### Your working rules
- Discuss, fine tune, then commit. Add to history; do not overwrite it.
- One issue at a time, in plain words with analogies.
- Fallbacks and logs for every limit. Keep running costs low.

---

## 2. For engineers, recruiters and faculty

### Problem
Most retail study looks at past prices alone. A price is what remains after buy and sell orders have matched.
Question: do the order book, trading activity, company events and the wider economy, taken together, help predict short price moves by more than trading costs? **This is not yet known.**

### Approach: Black Box Flow
We cannot observe why traders decide. We observe what goes into the market and what comes out, and study the link.
The [attribute list](MAPS/BLACKBOX.md) names 11 inputs and 14 outputs. The first module studies order flow imbalance.

### Planned architecture
```mermaid
flowchart LR
  S["Sources: brokers, exchanges, economy, news"] --> C["Connectors, one plug-in per source"]
  C --> R["Raw vault, never edited"] --> Q["Quality checks"] --> K[("Clean store")]
  K --> B["Build: features and strategy plug-ins"] --> T["Backtest with costs"] --> P["Paper trade"] --> L["Live with safety limits"]
```

### Design choices
| Choice | Reason |
|---|---|
| Data and backtester before strategies | every idea is judged the same way |
| Raw data kept as received | clean data can always be rebuilt and audited |
| One permanent ID per instrument | broker codes differ and change |
| Session tag on every record | exchange timings changed during 2026 |
| One clock (NPL time over NTP), source time also kept | delays can be measured |
| Automatic login, fallback levels, visible warnings | a silent stop loses live data |
| One plug-in contract for all strategies | rules, ML and other methods are compared fairly |

All choices with rejected alternatives: [decision log](ACTIVE_DOCS/DECISIONS.md).

### Research method
- Each hypothesis states in advance what would disprove it.
- Pass and fail rules are written before an experiment runs.
- Past data is split into build, tune and a locked test used once.
- All trading costs are counted and every variant tried is logged.

### Planned and built
| Part | State |
|---|---|
| Project workflow tools (`tools/`) with tests | built, from the [project template](https://github.com/dhanlobhehrishikesh07/project-template) |
| Automatic repository check | built |
| Studies [S001](RESEARCH/studies/S001_foundations_and_data/STUDY.md) (data) and [S002](RESEARCH/studies/S002_order_flow_and_price_formation/STUDY.md) (order flow) | planned, nothing measured |
| Study [S003](RESEARCH/studies/S003_trend_fatigue/STUDY.md) (trend fatigue, redo of earlier work) | planned, old claims unverified |
| Collector, backtester, strategies, live trading | not built |

### Read further
[Data collection plan](RESEARCH/data_collection/README.md) · [Design](ACTIVE_DOCS/DESIGN.md) · [Plan board](MAPS/README.md) · [Project story](STORY.md)

---

## 3. For everyone

### What are we doing?
Think of a vegetable market. Buyers call out what they will pay, sellers call out what they want, and a deal happens when the two meet.
A stock market works much the same way, by computer. The price you see on the news is only the **last deal**.

We want to look at more than that last deal:

| What we look at | Market-stall picture |
|---|---|
| How many are waiting to buy or sell | the queue at each stall |
| How much is being traded | how crowded the bazaar is |
| Company results and announcements | news about the seller's farm |
| Interest rates, oil, world markets | weather and diesel prices |

### What is Black Box Flow?
We cannot read people's minds. We can see what they heard and what they then did.

```mermaid
flowchart LR
  A["What goes in: news, results, economy"] --> M["The market: people decide"] --> B["What comes out: prices, queues, trading"]
```

### How will we know if it works?
Like an exam with a sealed question paper. We write the pass mark first, practise on old data, then test once on data the method has never seen. If it fails, we say so.

### What we do not claim
- No profit has been shown. Nothing has been tested yet.
- This is not investment advice, and no tips are given.
- Many trading ideas fail after costs. This one may too.

### Why the name?
Kubera is the keeper of wealth in Indian tradition.

---

Research only. No passwords, account details or market data are stored in this public repository.
How work sessions run: [HOW_TO_USE.md](HOW_TO_USE.md).

Parked idea: [multi-valve market twin](MAPS/strategies/ideas/IDEA_multivalve_twin.md).
