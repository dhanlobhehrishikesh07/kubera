# 2. Sources, accounts and fallbacks

## Accounts
| Account | State | Use | Cost (comparison sites; confirm with broker) |
|---|---|---|---|
| Angel One | have | first connector | free API |
| Sharekhan | have | cross-check history | free API |
| Upstox | to open | long history, backup feed | 0 first year, then 300 + GST a year (non-BSDA) |
| Fyers | to open | deeper book, small intervals | 0 |
| Dhan | to open | 200-level book | account 0; data API 499 + tax a month, subscribe only when testing |
| Zerodha | optional, later | cross-check | data API 500 a month |

## Attributes to sources (IDs: ../../MAPS/BLACKBOX.md)
| Attributes | Primary | Backup |
|---|---|---|
| O01, O03, O06, O07, O14 live | Angel One | Upstox, Fyers, Dhan |
| O02, O04 history | NSE/BSE daily files (daily); Angel One (intraday) | Upstox, Fyers, Sharekhan |
| O09, O10, O11 | Angel One | NSE F&O files |
| O05, O08, O12, O13 | NSE/BSE files | broker index feed (O12, O13) |
| I01, I02, I03 | NSE announcements and actions | BSE |
| I05, I09, I11 | NSE reports, index provider notices, calendar | to find |
| I04, I08 | RBI, MOSPI, SEBI, exchange circulars | to find |
| I07 | broker API (MCX, currency) | another broker |
| I06, I10 | to be chosen | to be chosen |

Availability is not yet confirmed by any call from this project. Check each source's terms of use.

## Fallbacks
| Problem | Fallback | Log |
|---|---|---|
| Live feed drops | second broker records in parallel | gap start and end |
| No past data | next broker, then exchange files | which source answered |
| No past order book | NSE samples, own recordings; buy NSE data only if results justify | not available |
| Interval not offered | build from finer data | derived |
| PC or internet off | second machine or cloud server | missed window |
| Sources disagree | keep both; exchange file decides daily values | mismatch |

Never fill with guesses. Never mix sources without a source tag.

## Notes from the 2026-12-27 review
- No new account is needed for build step 1 (made-up data). Angel One is used from step 2; Upstox and Fyers can wait until step 5.
- Dhan data API: ₹499 plus taxes a month, seen on Dhan's support pages on 2026-12-27. Subscribe only when testing.
- Other costs in the table above are still unconfirmed.
- Keep running costs low: prefer free sources; no paid hardware or colocation.
