# Trend fatigue: model specification

Marks: **[old]** written in the old material, **[proposed]** new suggestion not yet approved, **[missing]** not known.
Nothing here is built.

## Idea
[old] Indicators are engines; their derivatives are vibration sensors. When engines rev but price will not climb, the trend is stalling.
Small weaknesses build up before a reversal, like material fatigue.

## Pipeline
| # | Stage | Old | Rebuild rule [proposed] |
|---|---|---|---|
| 1 | Telemetry | OHLC to 15 minute candles | closed candles only; raw kept as received; session tag on each |
| 2 | Engines | 11 indicators, Savitzky-Golay D1 to D13 | past-only filter (evaluate at the last point); start with D1, D2 |
| 3 | Wind tunnel | lead-lag scoring, RFECV, 224 to 114 features | selection on training days only, inside each split |
| 4 | Autopilot | decision tree, stall or stable | time-ordered splits with a gap; no shuffling |
| 5 | Cockpit | live YFinance feed with alerts | same feature code as backtest; data source decided by D011 rules |

[old] Script names: `engcatlog.py`, `addderavt.py`, `engienselcotrwindtunenl.py`, `flightmodelrophas2.py`, `relllinc.py`.

## Definitions
| Item | Status |
|---|---|
| The 11 indicators | [missing] |
| How 224 features were formed | [missing] |
| Stall label | [missing]. [proposed] in an uptrend, price falls by k times its normal movement (ATR) within N candles; mirror for downtrends |
| Trend | [missing]. [proposed] to be fixed with the owner before any run |
| Dynamic K-Scaling | [missing] formula; [old] filters sideways noise |
| Lead-lag scoring | [missing] details |
| Date range, train and test split | [missing] |

## What the output must say (plug-in contract, DESIGN.md)
Time, valid until, time frame, share, action (warn, no trade), size of move, confidence, reason. Trust is assigned by the system from unseen data.

## Measures [proposed]
Stall precision, stall recall, false alarms per day, warning lead time in candles, result per warning after costs.
Baselines: majority class, trend continues, moving average cross, RSI threshold, random alarms at the same rate.

## Later ideas [old]
Fleet mode, chart vision layer (CNN), reinforcement learning to tune K and thresholds. Each enters only as a one-change experiment after G007.
