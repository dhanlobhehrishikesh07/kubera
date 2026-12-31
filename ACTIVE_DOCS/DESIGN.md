# Design

## Overview
Kubera researches trading strategies for the Indian market (NSE and BSE), tests them honestly, and only then considers live use.

Path: data -> build strategy -> tune -> one locked test -> paper trade -> small money -> scale up.

## Architecture (confirmed by owner 2026-12-27)
Three sections, built in order; each stands on the one below.
1. Build: data and strategy plug-ins.
2. Backtest: replay, score, compare, assign trust.
3. Live: paper trade, then real money. Automation level and capital rules are decided when we get here.

Plug and play: any strategy can be built, backtested and deployed on any asset and any time frame.

### Plug-in contract (draft)
Rules, ML models, signal processing, stochastic and financial maths models, LLM agents and combinations all follow it.
- Input: only data available at time t. Declares data needs, time frame and settings.
- Output: richer than buy / sell / hold. Draft fields: time t, valid until, time frame, asset, action type, how much (target position), price limits and exits, the strategy's own confidence, reason. New output types can be added.
- Trust is separate from confidence: the system assigns it from results on unseen data, and it can change over time.
- Time is a variable: strategies and combinations may depend on time of day, date or market period.

### Combiner
The first version uses fixed weights. The contract stays ready for market-state switching, ML and agent workflows.

### Time frames
The finest the data source supports, down to ticks. The engine processes events in time order, so bars are built from finer data.

### Precision rules
Filters use only past values. ML is trained on earlier periods and tested on later ones. LLM agents are judged mainly on data after their training cutoff.

## Requirements (what "done" means for the whole project, each measurable)
Proposed; the owner confirms numbers before any test.
- Pass rule per strategy is written before testing (benchmark, return after costs, maximum drawdown).
- Past data is split into build, tune and a locked holdout used once; walk-forward testing follows.
- All costs are counted. Every variant tried is logged.
- Scope over time: all segments and time frames. Start: NSE shares, daily prices.

## Constraints
Public repository: no keys, account details, holdings or downloaded market data. Research only, not financial advice; live orders need a separate decision.

## Components and data flow
Data fetcher -> cleaner and adjuster -> local store -> backtester (strategy + costs) -> reports -> paper trading -> order handler with safety controls.

## Interfaces that must not break
The same strategy code runs in backtest, paper and live; only the data source and order handler change.

## Risks: risk | how we would notice | what we would do
| Risk | How we would notice | What we would do |
|---|---|---|
| Bad or unadjusted data | Price jumps; mismatch with exchange files | Check and adjust before use |
| Overfitting | Result vanishes with small setting changes or on holdout | Reject the strategy |
| Real fills differ from paper | Slippage in the small-money stage | Update cost model; do not scale |
| Runaway live system | Loss or order limit reached | Daily loss limit, position limit, kill switch |

## Data collection (planned, not built; added 2026-12-27)
Feeds the Build, Backtest and Live sections. Plan: `RESEARCH/data_collection/`. Decisions: D008 to D012.
- Raw data is kept as received; clean data is rebuilt from it.
- Every record has a Kubera instrument ID, a market session tag, source time and our received time.
- No silent errors: fallbacks, flags, logs and visible warnings.

## Planned modules of Black Box Flow (added 2026-12-31)
Order flow imbalance (S002) and trend fatigue (S003). Each becomes a plug-in only after its gates pass.
