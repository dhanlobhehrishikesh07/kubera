# E001 : Check broker prices against official exchange file

ID: E001
Study: S001
Stage: 0
Kind: calibration
Status: planned
Tests: H002
Registered: 2026-12-27
Repeats: 3
Script: RESEARCH/studies/S001_foundations_and_data/scripts/e001_check_broker_prices_against_official_exc.py
Outputs: results/E001_<run>.zip
Pass rule: At least 99 percent of sampled closes within 0.05 rupee of the official file, with no unexplained difference
Fail rule: Below 99 percent, or an unexplained difference
Correction: 2026-12-30, before any run (P001). A close matches if it is within 0.05 rupee of the official close, either unchanged or rescaled by the official split and bonus factors. One series must follow one of the two throughout. At least 99 percent must match, and every other difference needs a reason from an official source. This also applies to gate G001. Rule and tests: ../scripts/price_rule.py, ../scripts/test_price_rule.py
Changed: Share (one with a known split or bonus, two without)
Held fixed: Date range, daily interval, broker
Controls: Official exchange daily file for the same dates
Metrics: match_pct, mismatch_count, jump_ratio_on_ex_date
Confounds: Adjusted and unadjusted series differ by design; compare around the ex-date separately
Notes to record: Shares, dates, broker, any errors

<!-- Kind: calibration (checks the instrument) | measure | control | spike (prototype of a direction, code in the study's spikes/ folder) | replay (re-analysis of existing evidence, no owner run).
     Status: planned (card written, script not yet built) | ready (script tested in the sandbox AND a run sheet exists, waiting for the owner) | analyzed | abandoned.
     Pass rule and Fail rule are pre-registered: they may not be edited once Status is `ready`. Change the plan with a new experiment card or a `Correction:` line. -->

## Procedure
Written with the script in R-BUILD. API keys stay on the owner's PC.

## Analysis plan
Compare close by close for 3 shares; report match percentage and the price ratio on the ex-date.

## Results
[Filled in R-ANALYZE only. One table row per run.]
| run | setting | metrics | verdict (supports / refutes / inconclusive) | evidence id |
|---|---|---|---|---|
