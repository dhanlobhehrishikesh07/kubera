# S003 : Trend fatigue

ID: S003
Title: Trend fatigue
Type: explore
Status: planning
Stage: 0
Instrument trust: untrusted
Baseline: none
Depth: standard
Domain: markets
Created: 2026-12-31

<!-- Depth: standard | deep (deep adds the academic layer of PROTOCOL rule 13: background, statistics plan, ablations, data dictionary). Domain: none | markets (copies templates/domains/<name>.md into the study as DOMAIN.md).
     Type: explore (find a cause) | explore (try an architectural direction, end with go / no-go) | optimize (baseline vs candidate).
     Status: planning | running | paused | closed.   Instrument trust: untrusted | trusted | n/a.
     Instrument trust is `untrusted` until a calibration / control experiment shows the measuring tool gives the right answer on a known input.
     While untrusted, every hypothesis and finding is capped at confidence `low` (validate.py enforces this).
     Baseline: optimize studies only; the experiment id that measures the starting point (E###). Others: none. -->

## Research questions
RQ1: Using only past candles, can fatigue features warn of a trend reversal (stall) on unseen days better than simple baselines?
RQ2: How much can a filter that sees future candles inflate accuracy?
RQ3: Are the warnings worth more than trading costs?

## Why it matters (link to the main plan)
Yes: add trend fatigue as Module 2 of Black Box Flow (ST002), then as a strategy plug-in. No: keep the result as a recorded negative; the plan is unchanged.
No task waits on this study yet. See [PLAN.md](PLAN.md) for stages, homes and upkeep, and [SPEC.md](SPEC.md) for the model itself.

## Background
The owner built this earlier; code and data are lost. Old accuracy figures are unverified ([evidence V001](evidence/digests/V001/old_work_transcript.md), finding F-01).
An illustration on made-up random prices ([script](spikes/leak_illustration.py), 20000 candles, 5 seeds, window 11, order 3) predicting the next candle's direction from the first derivative:
with future candles visible, 67.2 to 68.4 percent; past only, 49.9 to 51.0 percent. This shows the risk. It does not show what the old code did, and it is not the E007 result.

## Stages
- Stage 0: trust the feature code (old claims filed: E006; leak and random data test: E007). Gate G005.
- Stage 1: enough 15 minute history. Gate G006.
- Stage 2: past-only model against baselines, adding one thing at a time. Gate G007.
- Stage 3: costs and locked test, then paper trading. Gate G008.

## Instrument
Feature and labelling code (not built yet). Untrusted until E007 passes.

## Environment constants
To be recorded when code exists: library versions, data source, download date. Candle size 15 minutes is proposed, not approved (D002 says daily first).

## Threats to validity
- Future leak through centred filters, feature selection on all data, scaling on all data, or labels that overlap the split.
- High order derivatives are likely mostly noise.
- One share (RELIANCE) may not represent others.
- Many variants tried: the best one can look good by luck. Log every trial.
- One class being common can make overall accuracy look high.
- The old code is lost, so a rebuild is a new model, not a reproduction.

## Original material
[Slides, presentation and pictures](originals/README.md), kept unchanged.
