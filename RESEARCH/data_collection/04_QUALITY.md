# 4. Quality, logging and recovery

Promise: no silent errors. Zero errors cannot be promised.

## Checks
- Schema and type; impossible values (negative price or volume, bid above ask in the `normal` session).
- Duplicates, time going backwards, gaps.
- Volume jumps larger than last traded quantity (missed trades, E004).
- Cross-source comparison; exchange file for daily values (E001, allow for split and bonus adjustment).
- Checksum on every raw file.

## Flags
ok, suspect, missing, derived, not_available. Nothing is deleted; bad rows are flagged.

## Logs
Start and stop, settings used, versions, request errors, retries, gaps, mismatches, daily summary report.

## Recovery
Retry with waiting time, reconnect and resubscribe, restart after crash, backfill from history where a source allows, mark the rest missing.

## Daily login and fallback levels
The collector logs in by itself before `live_window` starts. Passwords and keys stay in a local `.env` file, never in GitHub or in logs.
Whether each broker allows unattended login is not yet confirmed; where it does not, level 3 is the normal route.

| Level | When | Action | Warning |
|---|---|---|---|
| 1 | login or feed fails | retry with waiting time | yellow |
| 2 | retries fail | discard the session and log in fresh | orange |
| 3 | fresh login fails | ask the owner to log in by hand | red |
| 4 | primary still down | record from a backup broker, if one is set up; keep trying level 3 | red |
| 5 | no source works | record the gap, keep trying, backfill later where possible | red |

Level 4 starts without waiting for the owner to act.

## Warnings for a human
- Shown on screen in plain words: what failed, since when, what is being done, what to do.
- Colour and a word together (OK, WARNING, ACTION NEEDED), so colour is not the only sign.
- Red warnings add a sound and stay until the owner acknowledges them. They clear only after data flows again.
- A status line always shows the source in use and the time of the last data received, so a frozen collector is visible.
- A screen warning cannot reach the owner if the PC is off or nobody is near it. A phone alert may be added later.

## One project clock
The whole project uses one reference: Indian Standard Time as kept by CSIR-NPL, read over NTP. It is free.
This is not an exchange feed clock. Which server NSE and BSE use themselves is not confirmed by this project.

| Order | Time source |
|---|---|
| 1 | time.nplindia.org or time.nplindia.in (NPL) |
| 2 | samay1.nic.in, samay2.nic.in (NIC) |
| 3 | in.pool.ntp.org |

- The PC is synced before `live_window` starts and checked during the day. The source in use and the measured offset are logged.
- Every record keeps both `event_time` (from the source) and `received_time` (our clock), stored in UTC and shown in India time. A source time is never overwritten.
- Proposed limits (settings): offset over 0.2 s warns; over 0.5 s, or no successful sync, flags records `suspect`. To be tuned after real measurements.
- A sudden jump of the PC clock is detected with a timer that never goes backwards, and is logged.
- If NTP is blocked or all sources fail, collection continues, with a warning and `suspect` flags.
