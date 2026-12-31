# E007 : Future leak and random data test

ID: E007
Study: S003
Stage: 0
Kind: calibration
Status: planned
Tests: H006
Registered: 2026-12-31
Repeats: 5
Script: RESEARCH/studies/S003_trend_fatigue/scripts/e007_future_leak_and_random_data_test.py
Outputs: results/E007_<run>.zip
Pass rule: Zero past feature values change when future candles are changed, AND past-only direction accuracy on random prices is within 3 points of the majority baseline in every run
Fail rule: Any past value changes, or past-only accuracy is more than 3 points above the baseline
Changed: Random seed
Held fixed: Feature settings, number of candles, library versions
Controls: A centred filter as known leaky input: the test must catch it
Metrics: changed_past_values, past_only_pct, centred_pct, baseline_pct
Confounds: Made-up prices lack real structure; passing shows no leak, not usefulness
Notes to record: Library versions and any errors

## Procedure
Written with the script in R-BUILD.

## Analysis plan
Count changed past values; compare accuracies seed by seed. Pass numbers are proposed until the status is `ready`.

## Results
| run | setting | metrics | verdict (supports / refutes / inconclusive) | evidence id |
|---|---|---|---|---|
