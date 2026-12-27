# 3. Record format and storage

Every record: source, instrument, attribute id, event_time, received_time, value, interval, market session, quality flag, raw file reference.

```
DATA/raw/<source>/<date>/       as received, compressed, never edited, SHA-256 per file
DATA/clean/<attribute>/<date>/  rebuilt from raw at any time
DATA/frozen/<snapshot_id>/      backtest snapshots, read only
DATA/logs/                      run, gap, error, mismatch logs
```
Proposed: compressed JSON lines for raw, Parquet for clean. To decide at build time.
Data and keys never go to GitHub. Before any data is written, extend .gitignore to cover DATA/clean, DATA/frozen and DATA/logs.
Keep a private second copy of raw data.

## Market session tag
Every record says which part of the market day it belongs to. Needed for live, past and backtest data.

| Tag | Meaning |
|---|---|
| pre_open | opening auction before normal trading |
| normal | continuous trading |
| closing_auction | auction that sets the closing price |
| post_close | trading at the closing price afterwards |
| closed | outside market hours |
| whole_day | daily values that cover the full day |
| unknown | timing for that date not confirmed |

The tag comes from a dated timing table (settings file, built in step 1), using the record's event time, date and instrument.
Old data keeps the timing that applied on its own date. An unconfirmed date gives `unknown`, never a guess.

### Timing changes noted so far (confirm with NSE circulars before use)
| From | Shares with F&O | Other shares |
|---|---|---|
| 3 Aug 2026 | normal to 15:15, closing auction 15:15 to 15:35 | normal to 15:30 |
| 7 Dec 2026 | normal to 15:30, closing auction 15:30 to 15:40; F&O to 15:45 | normal to 15:30 |

Source: broker and market websites, read on 27 Dec 2026. Timings before 3 Aug 2026 are still to be recorded.

## Instrument IDs
Each broker uses its own code for the same instrument, so we give every instrument one permanent Kubera ID.
`instrument` in a record means this ID. The source's own code is kept in the raw file.

| Kept in the mapping table | Rule |
|---|---|
| Kubera ID | never changed or reused |
| Source and its code, with from and to dates | codes can change or be given to another contract |
| Shares | matched by ISIN and exchange; a new ISIN or symbol is linked to the same Kubera ID after checking |
| Futures and options | matched by exchange, underlying, expiry, strike and type |

Each source's instrument list is saved to the raw vault every collection day. An unmatched or doubtful code is logged, never guessed.
