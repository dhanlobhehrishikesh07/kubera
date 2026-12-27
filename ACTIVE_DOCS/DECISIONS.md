# Decisions

One line each: `- D### | date | decision | why | alternatives rejected`

- D001 | 2026-12-27 | Data and backtester before strategies | so every idea is judged the same way | writing strategies first
- D002 | 2026-12-27 | Start with NSE shares on daily prices | simplest data; other segments later | starting with intraday or futures and options
- D003 | 2026-12-27 | Public repository, without secrets or market data | easy for AI tools to read | private repository
- D004 | 2026-12-27 | Three sections: build, backtest, live | each rests on the one below; live rules decided later | designing live rules now
- D005 | 2026-12-27 | One plug-in contract with rich output, size, time and trust | any method, asset and time frame can plug in | buy / sell / hold only
- D006 | 2026-12-27 | First combiner uses fixed weights | proves the contract before complex workflows | dynamic or ML combiner first
- D007 | 2026-12-27 | Engine supports events down to ticks | shortest time frame shapes the architecture | daily bars only
