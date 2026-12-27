# E002 : Angel One daily history depth

ID: E002
Study: S001
Stage: 1
Kind: measure
Status: planned
Tests: H001
Registered: 2026-12-27
Repeats: 3
Script: RESEARCH/studies/S001_foundations_and_data/scripts/e002_angel_one_daily_history_depth.py
Outputs: results/E002_<run>.zip
Pass rule: 10 or more years returned with under 1 percent missing trading days for shares listed that long
Fail rule: Fewer than 10 years, or 1 percent or more missing
Changed: Share
Held fixed: Daily interval, Angel One API, request date
Controls: Official exchange trading calendar
Metrics: first_date, years, missing_days_pct
Confounds: Recent listings have short history; rate limits can look like missing data
Notes to record: Request date, errors, limits hit

<!-- Kind: calibration (checks the instrument) | measure | control | spike (prototype of a direction, code in the study's spikes/ folder) | replay (re-analysis of existing evidence, no owner run).
     Status: planned (card written, script not yet built) | ready (script tested in the sandbox AND a run sheet exists, waiting for the owner) | analyzed | abandoned.
     Pass rule and Fail rule are pre-registered: they may not be edited once Status is `ready`. Change the plan with a new experiment card or a `Correction:` line. -->

## Procedure
Written with the script in R-BUILD. API keys stay on the owner's PC.

## Analysis plan
Per share: earliest date and missing days; 3 shares.

## Results
[Filled in R-ANALYZE only. One table row per run.]
| run | setting | metrics | verdict (supports / refutes / inconclusive) | evidence id |
|---|---|---|---|---|
