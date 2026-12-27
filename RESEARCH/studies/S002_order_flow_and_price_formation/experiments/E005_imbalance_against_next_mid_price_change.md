# E005 : Imbalance against next mid price change

ID: E005
Study: S002
Stage: 1
Kind: measure
Status: planned
Tests: H004,H005
Registered: 2026-12-27
Repeats: 3
Script: RESEARCH/studies/S002_order_flow_and_price_formation/scripts/e005_imbalance_against_next_mid_price_change.py
Outputs: results/E005_<run>.zip
Pass rule: On each of 3 unseen days, direction accuracy at 10 seconds beats the majority class baseline by 3 points or more AND mean predicted move exceeds spread plus charges (report both separately)
Fail rule: Either condition not met
Changed: Test day
Held fixed: Shares, 5 level imbalance formula, 10 second horizon, model fitted only on earlier days
Controls: Shuffled imbalance; majority class baseline
Metrics: accuracy_pct, baseline_pct, mean_move_rupee, cost_rupee
Confounds: Market wide moves; spoofed orders; missed packets
Notes to record: Dates, shares, big news on the day

<!-- Kind: calibration (checks the instrument) | measure | control | spike (prototype of a direction, code in the study's spikes/ folder) | replay (re-analysis of existing evidence, no owner run).
     Status: planned (card written, script not yet built) | ready (script tested in the sandbox AND a run sheet exists, waiting for the owner) | analyzed | abandoned.
     Pass rule and Fail rule are pre-registered: they may not be edited once Status is `ready`. Change the plan with a new experiment card or a `Correction:` line. -->

## Procedure
Written with the script in R-BUILD, after E004 is analyzed.

## Analysis plan
Accuracy against baseline and move against cost, day by day. H004 and H005 judged separately.

## Results
[Filled in R-ANALYZE only. One table row per run.]
| run | setting | metrics | verdict (supports / refutes / inconclusive) | evidence id |
|---|---|---|---|---|
