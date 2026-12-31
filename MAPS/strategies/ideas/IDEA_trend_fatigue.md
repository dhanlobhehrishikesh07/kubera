# Idea: trend fatigue (Airplane Fatigue Model)

**Status: PARKED** (saved 2026-12-31). Owner's earlier work, to be redone step by step.
Belongs to: [ST002 Black Box Flow](../ST002_black_box_flow.md). A candidate second module.

Update (2026-12-31): now studied as [S003](../../../RESEARCH/studies/S003_trend_fatigue/STUDY.md). The status above and section 9 are history; the study is the current plan.

## 1. Where this comes from
The owner built it earlier, solo, in first year. The code and data are lost. This page was written from the old presentation
(2 slides of PDF) and pitch deck (2 slides). Nothing here was re-run or checked. The original files and their pictures are not stored here.

## 2. The starting seed (owner's words from the old presentation)

> What if a stock market could tell you it's about to stall — before it falls?
> Problem Analysis :- current Indicator are lagging (they tell after market already shows reaction ).
> Do machines shutdowns directly or they give some prior signals ?
> Do relations fails in one day or there are long going signs ?
> Nothing in the world stops suddenly, there is long run degradation which leads to failure.
> What if stock market going up is on some virtual engine ,market forces ,
> If we observe there long run degradation we can find market trend reversals
> Engine failures of stock market.

"What we found" (old claim): the market shows the same trend; many small fractures lead to total failure.

## 3. Picture
A price trend is an aircraft in flight, with thrust, drag, altitude and structural fatigue.
Technical indicators are its engines; their derivatives are vibration sensors. Engines rev but the price will not climb: a **stall**.

## 4. Old process

| Stage | What was done | Script named in the old presentation |
|---|---|---|
| 1. Telemetry | Raw OHLC cleaned into 15-minute candles | none named |
| 2. Engines (calibration, mesh) | 11 indicators, Savitzky-Golay derivatives D1 to D13 | `engcatlog.py`, `addderavt.py` |
| 3. Wind tunnel | Lead-lag scoring and RFECV, 224 features cut to 114 | `engienselcotrwindtunenl.py` |
| 4. Autopilot | Decision tree learns "stall or stable" | `flightmodelrophas2.py` |
| 5. Cockpit | Live YFinance feed, real-time stall alerts | `relllinc.py` |

Script names are copied as written. Matching them to stages is the assistant's reading. "Dynamic K-Scaling" was used to filter sideways noise.

## 5. Old results (unverified claims, not findings)

| Measure | Reported |
|---|---|
| Directional interval accuracy | 98.93% (the pitch says 98.9% on NSE RELIANCE) |
| Sideways detection accuracy | 97.69% |
| Overall fatigue (stall) call accuracy | 69.87% |

Reported from a simulation on an "audit dataset".

## 6. Ideas listed for later
- Fleet mode: many stocks, sector-wide fatigue scans.
- Vision layer: CNNs reading chart shapes, combined with the derivative maths.
- Learned autopilot: reinforcement learning to tune K and thresholds.

## 7. Missing (do not guess; choose again and say so)
Names of the 11 indicators, how the 224 features were built, the stall label rule, the K-Scaling formula, lead-lag scoring details,
date range, train and test split, baselines and costs.

## 8. Cautions (assistant's review)
- A Savitzky-Golay filter normally uses candles on both sides of a point. If the old code did that, it saw the future and the accuracy is too high. Not checkable without the code.
- Choosing features on the full data would also leak.
- High derivatives such as D13 are likely mostly noise.
- High overall accuracy can come from one common class. Judge caught reversals, false alarms and warning time.

## 9. Proposed redo plan (discussed, not yet approved)

| Step | What | Move ahead only if |
|---|---|---|
| 0 | File the old claims as retroactive evidence | Filed |
| 1 | Define trend, stall, time limit, shares, indicators | Owner approves |
| 2 | Change future candles, check past signals stay the same; also run on made-up random prices | No leak, no skill on random data |
| 3 | Check how much 15-minute history Angel One gives | Enough for train, validation and a locked test |
| 4 | Few indicators, D1 and D2, decision tree | Beats simple baselines on unseen days |
| 5 | Add indicators and derivatives one change at a time | Each improves unseen results, or is dropped |
| 6 | Backtest with costs, then paper trade | Still positive after costs |

Pass rules are written before any result is seen.

## 10. Open questions
- Keep 15-minute candles? D002 says daily first, so this needs a new decision.
- Stall definition. Proposal: in an uptrend, price falls by a set multiple of its normal movement within N candles; mirror for downtrends.
- Start steps 0 to 2 alongside the collector, or wait?
- Coursework or portfolio (study marked `deep`)?

Correction: 2026-12-31, the original files are now stored in [originals](../../../RESEARCH/studies/S003_trend_fatigue/originals/README.md).
