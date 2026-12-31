# Text of the old presentation and pitch (transcribed 2026-12-31)
Originals (not stored in this public repository): "Airplane_Fatigue_Model_Pitch.pptx" (2 slides), "Untitled presentation.pdf" (2 pages). Personal ID and club contact lines are left out.

## Title
Modeling Stock Market Like an Aircraft using AI. Also called the Airplane Fatigue Model.

## Pitch claims
A price trend is treated like an aircraft in flight: thrust, drag, altitude, structural fatigue. Eleven technical indicators are "engines"; 13 orders of derivatives are vibration sensors.
13 orders of derivatives tracked. 224 to 114 engineered features, auto-pruned by RFECV. 98.9% directional accuracy on NSE: RELIANCE. Built solo, in first year.

## Pipeline
Telemetry: raw OHLC to clean 15-minute candles. Engines: 11 indicators, Savitzky-Golay D1 to D13. Wind tunnel: lead-lag scoring, 224 to 114 features. Autopilot: decision tree, stall or stable. Cockpit: live YFinance feed, real-time stall alerts.

## Execution steps as written
1 Engine Calibration (engcatlog.py). 2 Kinematic Mesh Generation (addderavt.py). 3 Wind Tunnel Selection (engienselcotrwindtunenl.py). 4 Autopilot Training (flightmodelrophas2.py). 5 Real-Time Operational Cockpit (relllinc.py).

## Results as written ("simulation using the audit dataset")
| Metric | Achievement | Old interpretation |
|---|---|---|
| Directional Interval Accuracy | 98.93% | Directional stability of the primary flight path |
| Sideways Detection Accuracy | 97.69% | Dynamic K-Scaling filtering turbulence |
| Overall Fatigue Call (Stall) Accuracy | 69.87% | Identifying catastrophic trend exhaustion |

## Later ideas
Fleet mode (portfolio and sector scans). Vision layer (CNNs on chart shapes). Learned autopilot (reinforcement learning to tune K and thresholds).
