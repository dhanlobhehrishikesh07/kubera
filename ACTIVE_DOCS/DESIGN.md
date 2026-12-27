# Design

## Overview
Kubera researches trading strategies for the Indian market (NSE and BSE), tests them honestly, and only then considers live use.

Path: data -> build strategy -> tune -> one locked test -> paper trade -> small money -> scale up.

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
