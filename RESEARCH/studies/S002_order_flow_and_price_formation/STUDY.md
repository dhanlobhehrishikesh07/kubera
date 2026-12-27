# S002 : Order flow and price formation

ID: S002
Title: Order flow and price formation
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
RQ1: How much of the trading does a broker live feed miss?
RQ2: Does order book imbalance predict the next short price change on unseen days?
RQ3: Is that move larger than the spread plus charges?
See IDEA.md and INPUTS_OUTPUTS.md.

## Why it matters (link to the main plan)
Yes: add an order flow strategy plug-in and keep recording live data. No: order book data stays an extra input, work continues on daily data (S001, D002 unchanged).

## Stages
- Stage 0: know what the live feed delivers. Gate G003.
- Stage 1: test imbalance, then costs. Gate G004.

## Instrument
A live feed recorder (not built yet), Angel One SmartAPI. Untrusted until E004.

## Environment constants
Owner's PC and internet line; Angel One account. Versions recorded by the script.

## Threats to validity
- Snapshot feeds can hide trades and order cancellations.
- Packet arrival time is not exchange time.
- A few liquid shares do not represent the market.
- Closing auction trading may behave differently; record the session phase.
