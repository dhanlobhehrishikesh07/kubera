# Kubera: the story so far

Newest entry at the bottom. Add entries; do not edit old ones. To correct one, add a line starting `Correction:`.
Git history holds the exact file changes: `git log --stat`.

## 2026-12-27 · Start (b096d82)
Began from project template v3.0.0.

## 2026-12-27 · Setup (0f0985d, v002)
T001: project set up and baseline recorded. No product code yet.

## 2026-12-27 · First study planned (6f2ee1e, v003)
S001, foundations and data: can broker daily prices be trusted? Design overview written.

## 2026-12-27 · Architecture confirmed (499fb01, v004)
Three sections: build, backtest, live. Strategies are plug-ins.

## 2026-12-27 · The order flow idea (v005)
Owner's view: price comes from matching buyers and sellers, so study the trades and orders, not only LTP charts.
Recorded as S002 with its limits, a map of market inputs and outputs, hypotheses H003 to H005 and experiments E004, E005.
Nothing has been measured yet.

Open: build E004 (what the live feed misses); fix E001's pass rule for adjusted prices before building it.

## 2026-12-27 · Plan board
Added MAPS/: plan board, mind map, data flow and strategy pages, drawn as Mermaid diagrams.

## 2026-12-27 · Black Box Flow (ST002)
Owner described the market as a black box: input effects, output effects, tradable model outputs. Added the figure and attribute IDs. Nothing tested.

## 2026-12-27 · One strategy
Owner decided: Black Box Flow (ST002) is the single strategy and way of thinking. Order flow imbalance (ST001) is now its first module.

## 2026-12-27 · Data collection plan
Added RESEARCH/data_collection/: context model, sources and fallbacks, storage, quality, build order, handoff. Plan only, awaiting owner review.

## Data collection review, first changes
Collector running time became a setting used only for live data. Every record now carries a market session tag, because exchange timings changed in 2026.

## Data collection plan reviewed (v006)
Added: one ID per instrument, automatic login with fallbacks and warnings, one project clock from NPL time. Recorded D008 to D012. Still nothing built.

## One-click GitHub updates
First used to push the data collection review. Adopted as a guideline for all projects.

## Front page and automatic check
The README now speaks to three readers: the owner, engineers and everyone else. GitHub now checks every upload.

## 2026-12-30 · Multi-valve market twin, idea parked (v008)
Owner's intuition: model the market's black box as a digital twin with adaptive valves borrowed from MPSAS. Saved in the owner's own words in [the idea page](MAPS/strategies/ideas/IDEA_multivalve_twin.md). Nothing built or tested.

## 2026-12-30 · Price check rule fixed (v009)
E001's rule now allows for splits and bonuses, tested on made-up prices only. The plan's old review note was corrected. No experiment has run.

## 2026-12-30 · Exchange timings with evidence (v010)
Found timing changes on 3 August, 7 September and 7 December 2026. [Evidence and table](RESEARCH/data_collection/evidence/EXCHANGE_TIMINGS.md). Older gaps stay unknown.

## 2026-12-30 · Market session tag built (v011)
First small part of collector step 1: CODE/collector/session_tag.py, with tests. Unproved times answer unknown; the owner chose to fill them later. Step 1 is still open.

## 2026-12-31 · Old trend fatigue work saved (v012)
The owner's earlier Airplane Fatigue Model (code and data lost) was written down from its old slides in [the idea page](MAPS/strategies/ideas/IDEA_trend_fatigue.md). Old accuracy figures are unverified. Nothing built or tested.

## 2026-12-31 · Trend fatigue becomes study S003 (v013)
Old claims filed as evidence V001. [Study](RESEARCH/studies/S003_trend_fatigue/STUDY.md), specification and plan written. An illustration on made-up prices showed how a future-seeing filter can fake accuracy. Nothing measured on market data.

## 2026-12-31 · Old trend fatigue files stored (v014)
The original slides, presentation and pictures were added unchanged to [S003 originals](RESEARCH/studies/S003_trend_fatigue/originals/README.md).
