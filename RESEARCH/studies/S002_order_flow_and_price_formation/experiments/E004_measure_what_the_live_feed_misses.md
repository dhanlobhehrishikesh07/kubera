# E004 : Measure what the live feed misses

ID: E004
Study: S002
Stage: 0
Kind: calibration
Status: planned
Tests: H003
Registered: 2026-12-27
Repeats: 3
Script: RESEARCH/studies/S002_order_flow_and_price_formation/scripts/e004_measure_what_the_live_feed_misses.py
Outputs: results/E004_<run>.zip
Pass rule: In at least 5 percent of packets with new volume, the volume increase exceeds the last traded quantity (feed misses trades)
Fail rule: Under 5 percent of such packets
Changed: Share (3 liquid shares)
Held fixed: Snap quote mode, 30 minutes, same time of day, same PC and line
Controls: Synthetic packet stream with a known number of hidden trades (selftest)
Metrics: packets, hidden_trade_packet_pct, median_gap_ms
Confounds: Disconnects also create gaps; log and exclude them
Notes to record: Shares, date, time, disconnects

<!-- Kind: calibration (checks the instrument) | measure | control | spike (prototype of a direction, code in the study's spikes/ folder) | replay (re-analysis of existing evidence, no owner run).
     Status: planned (card written, script not yet built) | ready (script tested in the sandbox AND a run sheet exists, waiting for the owner) | analyzed | abandoned.
     Pass rule and Fail rule are pre-registered: they may not be edited once Status is `ready`. Change the plan with a new experiment card or a `Correction:` line. -->

## Procedure
Written with the script in R-BUILD. API keys stay on the owner PC.

## Analysis plan
Per share: percentage of packets with hidden trades and median gap; 3 shares.

## Results
[Filled in R-ANALYZE only. One table row per run.]
| run | setting | metrics | verdict (supports / refutes / inconclusive) | evidence id |
|---|---|---|---|---|
