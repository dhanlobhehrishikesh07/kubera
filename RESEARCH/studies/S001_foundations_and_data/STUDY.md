# S001 : Foundations and data

ID: S001
Title: Foundations and data
Type: explore
Status: planning
Stage: 0
Instrument trust: untrusted
Baseline: none
Depth: standard
Domain: markets
Created: 2026-12-27

<!-- Depth: standard | deep (deep adds the academic layer of PROTOCOL rule 13: background, statistics plan, ablations, data dictionary). Domain: none | markets (copies templates/domains/<name>.md into the study as DOMAIN.md).
     Type: explore (find a cause) | explore (try an architectural direction, end with go / no-go) | optimize (baseline vs candidate).
     Status: planning | running | paused | closed.   Instrument trust: untrusted | trusted | n/a.
     Instrument trust is `untrusted` until a calibration / control experiment shows the measuring tool gives the right answer on a known input.
     While untrusted, every hypothesis and finding is capped at confidence `low` (validate.py enforces this).
     Baseline: optimize studies only; the experiment id that measures the starting point (E###). Others: none. -->


## Research questions
RQ1: How many years of daily NSE share history, with how many missing days, can each broker API give at no fee?
RQ2: Are broker daily prices correct against the exchange's own files, and are they adjusted for splits and bonuses?

Background reading (not measurements, so no verdict): market structure, costs, algo trading rules, terminology. See `RESOURCES.md` and `GLOSSARY.md`.

## Why it matters (link to the main plan)
The backtester cannot be trusted before its data is. Yes: use a broker API as the data source. No: build the data pipeline on exchange daily files.

## Stages
- Stage 0: trust the instrument (check broker prices against the official file). Gate G001.
- Stage 1: choose the daily data source. Gate G002.
- Later (not planned yet): intraday data, BSE, futures and options.

## Instrument
Small download-and-compare scripts (not built yet), checked against official exchange daily files.

## Environment constants
Owner's PC; Angel One SmartAPI and Sharekhan API accounts. Versions to be recorded by each script.

## Threats to validity
- Broker data may be unadjusted (Sharekhan states this about its API).
- A sample of a few shares may not represent delisted or illiquid ones (survivorship).
- API limits and coverage can change; record the date of every download.
- Tick and minute data: availability, history depth and whether a live feed delivers every trade are not yet verified.
