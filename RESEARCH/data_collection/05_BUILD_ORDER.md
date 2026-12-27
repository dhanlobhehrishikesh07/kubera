# 5. Build order (each step is tested before the next)

1. Connector contract, settings (including `live_window`), market session tag with its timing table, instrument ID mapping, fallback levels and screen warnings, clock check, raw vault, logging, on made-up data.
2. Angel One: LTP, then volume, depth, open interest.
3. Live recorder and E004.
4. NSE daily files and E001 (fix its pass rule for adjusted prices first).
5. Sharekhan, Upstox, Fyers, Dhan.
6. Exchange announcements and economy releases.
7. World and news sources.

Start with a few busy shares.
