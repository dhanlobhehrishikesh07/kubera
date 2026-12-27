# Market inputs and outputs (first map, 2026-12-27)

"Effect" is the usual mechanism, not a guarantee. None of it is measured by this project yet.

## Inputs: what pushes traders to act
| Input | Examples | How it can affect price | Source |
|---|---|---|---|
| Company results and events | earnings, orders won, management change | changes what people think the share is worth; surprise matters more than the number | exchange announcements |
| Corporate actions | split, bonus, dividend, buyback | changes price per share or cash per holder | exchange files |
| Economy | RBI rate, inflation, GDP, budget | higher rates usually make shares less attractive | RBI, government releases |
| World | US markets, Asian markets, crude oil, rupee-dollar | overnight mood; oil and rupee change company costs and income | public data |
| Rules | taxes such as STT, margins, lot size, bans | changes cost and who can trade how much | SEBI, exchange circulars |
| Institutions | FII and DII net buy/sell | large steady demand or supply | exchange daily reports |
| Large deals | bulk and block deals, insider and pledge filings | shows big or informed holders acting | exchange reports |
| Index and fund flows | index add/remove, rebalancing | funds must buy or sell regardless of opinion | index provider notices |
| Attention | news, social media | brings in more buyers or sellers | news feeds |
| Time | opening, closing, expiry day, holidays | activity and volatility differ by time | calendar |

## Inside the box: live order data
| Attribute | Meaning | How it can affect price |
|---|---|---|
| Bid and ask | highest waiting buy, lowest waiting sell | a trade happens when one side accepts the other |
| Spread | ask minus bid | wide = costly and thin |
| Market depth | quantity waiting at each price | thin side gives way with less money |
| Imbalance | buy quantity against sell quantity | heavier buy side often leans price up for a short time; can be faked |
| Order add, change, cancel | events in the book | shows changing intention |
| Aggressor side | whether buyer or seller accepted the waiting price | steady aggressive buying tends to lift price |
| Trade size and rate | quantity and trades per second | shows urgency |

## Outputs: what the market publishes
| Output | Meaning | How people's reaction feeds back |
|---|---|---|
| LTP, last traded quantity and time | latest trade | the reference most traders react to |
| Open, high, low, close | period summary (the official close is not simply the last trade) | levels people watch |
| Volume, average traded price | how much, at what average | strong move on high volume is more widely believed |
| Delivery percentage (daily) | share of volume actually kept | hints at holding against day trading |
| Open interest (futures, options) | contracts still open | shows positions building or closing |
| Option prices, implied volatility, put/call ratio | cost and balance of bets on movement | expected size of moves; option sellers' hedging can push the share |
| Circuit limits, 52-week high and low | price bounds and landmarks | trading stops at limits; attention at extremes |
| India VIX, index level, sector indices | market-wide state | shares often move together |
| Market capitalisation | price times shares | decides index weight |

## Data access (web search 2026-12-27; vendor and blog claims to be confirmed with our own accounts)
| Source | Live depth | Cost | Note |
|---|---|---|---|
| Angel One SmartAPI (we have it) | 5 levels; SDK also has a 20-level mode | free | LTP, quote, full-quote and depth modes |
| Upstox | 5; 30 on a paid tier | no API subscription | long daily history claimed |
| Fyers | up to 50 | free standard plan | new account needed |
| Dhan | 5, 20, 200 (200 is one instrument per connection) | data API 499 rupees + tax a month | new account needed |
| Zerodha Kite Connect | 5 | 500 rupees a month | |
| NSE full order and trade history | every order event | students: 6,25,000 rupees a year per segment; trades only: 22,000 | orders released after 90 days |
| NSE sample files | every order event, small sample | free download | enough to learn the format and test code |

Not available to us: who is behind a live order, untriggered stop orders, hidden quantity.
Unverified: whether any broker feed delivers every trade (assume periodic snapshots until E004 is run).
