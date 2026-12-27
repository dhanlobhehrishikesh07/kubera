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
