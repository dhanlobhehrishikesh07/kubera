# 3. Record format and storage

Every record: source, instrument, attribute id, event_time, received_time, value, interval, quality flag, raw file reference.

```
DATA/raw/<source>/<date>/       as received, compressed, never edited, SHA-256 per file
DATA/clean/<attribute>/<date>/  rebuilt from raw at any time
DATA/frozen/<snapshot_id>/      backtest snapshots, read only
DATA/logs/                      run, gap, error, mismatch logs
```
Proposed: compressed JSON lines for raw, Parquet for clean. To decide at build time.
Data and keys never go to GitHub. Before any data is written, extend .gitignore to cover DATA/clean, DATA/frozen and DATA/logs.
Keep a private second copy of raw data.
