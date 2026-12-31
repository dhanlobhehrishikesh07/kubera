# Decisions

One line each: `- D### | date | decision | why | alternatives rejected`

- D001 | 2026-12-27 | Data and backtester before strategies | so every idea is judged the same way | writing strategies first
- D002 | 2026-12-27 | Start with NSE shares on daily prices | simplest data; other segments later | starting with intraday or futures and options
- D003 | 2026-12-27 | Public repository, without secrets or market data | easy for AI tools to read | private repository
- D004 | 2026-12-27 | Three sections: build, backtest, live | each rests on the one below; live rules decided later | designing live rules now
- D005 | 2026-12-27 | One plug-in contract with rich output, size, time and trust | any method, asset and time frame can plug in | buy / sell / hold only
- D006 | 2026-12-27 | First combiner uses fixed weights | proves the contract before complex workflows | dynamic or ML combiner first
- D007 | 2026-12-27 | Engine supports events down to ticks | shortest time frame shapes the architecture | daily bars only
- D008 | 2026-12-27 | Collector running time is the `live_window` setting, live data only (default 08:55 to 16:05 India time) | other markets have other hours; past data and backtest go by date | fixed hours in code
- D009 | 2026-12-27 | Every record carries a market session tag from a dated timing table | exchange timings changed in 2026; unknown dates stay `unknown` | assuming one timing for all dates
- D010 | 2026-12-27 | One permanent Kubera ID per instrument, mapped to each source's codes | brokers use different codes and codes change | using a broker's code or the symbol
- D011 | 2026-12-27 | Automatic login with five fallback levels and on-screen warnings a person can recognise | a silent stop loses live data for good | manual login only; log file only
- D012 | 2026-12-27 | One project clock: Indian Standard Time from NPL over NTP, with NIC and India pool as backups | free, national reference; no costly time hardware | PC clock unchecked; paid time source
- D013 | 2026-12-27 | Changes reach GitHub through a one-click update bundle (GITHUB_UPDATES.md) | owner does not need to type git commands | typing patch commands by hand
- D014 | 2026-12-27 | README has three sections: owner; engineers, recruiters and faculty; everyone | each reader finds what they need | one mixed page; template text
- D015 | 2026-12-27 | Automatic check on every upload: records, tool tests, file links, secret and data files | free on a public repo; warns early | checking by hand only
- D016 | 2026-12-30 | The multi-valve market twin is saved as a parked idea under ST002, with one home page | keep the intuition without delaying the collector | starting a study now; copies in several pages
- D017 | 2026-12-31 | The earlier trend fatigue work is saved as a parked idea under ST002 | keep the seed and process; redo it properly later | starting a study now; treating old accuracy as a finding
- D018 | 2026-12-31 | Trend fatigue becomes study S003, planned Module 2 of ST002 | owner asked for it to be maintained and wired in fully | leaving it only as a parked idea (D017)
- D019 | 2026-12-31 | The original trend fatigue files are stored in the public repository | owner states they are his and wants them online before deleting local copies | text summary only; private storage
