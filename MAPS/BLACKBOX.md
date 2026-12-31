# The black box: ST002 Black Box Flow

We cannot see why traders decide. We see what goes into the market and what comes out, and learn the link.

```mermaid
flowchart LR
  subgraph IN["Input effects"]
    I1["Company: results, announcements, corporate actions"]
    I2["Money: RBI rate, inflation, FII and DII"]
    I3["World: global markets, crude, rupee"]
    I4["Rules, index changes, calendar"]
    I5["Attention: news, social media"]
  end
  BOX["MARKET (black box)<br/>traders decide, orders match"]
  subgraph OUT["Output effects"]
    O1["Price: LTP, OHLC, average price"]
    O2["Activity: volume, delivery, large deals"]
    O3["Order book: bid, ask, depth"]
    O4["Derivatives: open interest, options, PCR"]
    O5["Mood: India VIX, index, breadth"]
  end
  subgraph TR["Model outputs, used to trade"]
    M1["Direction: up, down, no trade"]
    M2["Size of move and time limit"]
    M3["Risk and confidence"]
    M4["Traded on: share, future, option"]
  end
  IN --> BOX --> OUT --> TR
  OUT -. "traders react to outputs" .-> BOX
```

Rule: a model may use only what was already published at the moment it decides.

## Input attributes
| ID | Attribute | Gathered from | Known when | Story: feeling going in |
|---|---|---|---|---|
| I01 | Results | NSE/BSE announcements | when filed | exam marks: pride or disappointment |
| I02 | Company news (orders, management) | NSE/BSE announcements | when filed | family news: hope or worry |
| I03 | Split, bonus, dividend, buyback | NSE/BSE corporate actions | announced before ex-date | sweets being shared: feeling rewarded |
| I04 | RBI rate, inflation, GDP | RBI, MOSPI releases | release time | school fee rise: caution |
| I05 | FII and DII net buying | NSE daily report | after close | big wholesalers arriving or leaving: follow or fear |
| I06 | US and Asian markets, GIFT Nifty | NSE IX; a global data vendor | overnight and morning | neighbour town's mood: contagion |
| I07 | Crude oil, USD-INR | broker API (MCX, currency futures) | live | diesel price: cost worry |
| I08 | Tax, margin and rule changes | SEBI, exchange circulars | when issued | new market fee: irritation, holding back |
| I09 | Index add or remove | index provider notices | announced early | joining the school team: forced demand |
| I10 | News and social media | news feeds, sites (terms to check) | continuous | gossip at the stall: excitement or panic |
| I11 | Calendar: open, close, expiry, holiday | exchange calendar | known ahead | last bus time: urgency |

## Output attributes
| ID | Attribute | Gathered from | Known when | Story: feeling coming out |
|---|---|---|---|---|
| O01 | LTP, last quantity, time | Angel One live feed | live | last deal shouted: "that is the rate now" |
| O02 | OHLC candles | Angel One history; NSE daily file | period end | day's diary: highs of hope, lows of fear |
| O03 | Average traded price | Angel One live feed | live | what most paid: fair or overpaid |
| O04 | Volume | Angel One feed and history; NSE daily file | live | crowd size: conviction |
| O05 | Delivery percentage | NSE daily file | after close | taken home, not resold: trust |
| O06 | Bid, ask, spread | Angel One live feed | live | gap in haggling: doubt |
| O07 | Depth and total buy, sell quantity | Angel One live feed (5 or 20 levels) | live, snapshot | queues at stalls: eagerness, can be fake |
| O08 | Bulk and block deals | NSE/BSE reports | after trade | one buyer takes a truckload: someone is sure |
| O09 | Open interest | Angel One; NSE F&O file | live / daily | unsettled bets: tension building |
| O10 | Option price, implied volatility | Angel One; NSE F&O file | live | insurance premium: fear of a big move |
| O11 | Put/call ratio | Angel One | live | insurance against fall vs tickets for rise: caution or greed |
| O12 | India VIX | NSE; broker index feed | live | market's heartbeat: nervousness |
| O13 | Index, sector, advance-decline | broker feed; NSE files | live | whether the whole bazaar is busy: herd mood |
| O14 | Circuit limits, 52-week high and low | Angel One live feed | live | ceiling and floor: greed or despair |

Feelings are a memory aid, not measurements. One number can come from many motives.
Sources not marked as tested: none has been called by this project yet. The demo collector will confirm each.

Parked idea for the middle box: [multi-valve market twin](strategies/ideas/IDEA_multivalve_twin.md).

Module 2, trend fatigue, mainly uses O02 and O04: [study S003](../RESEARCH/studies/S003_trend_fatigue/STUDY.md). Which outputs it needs is not fixed until the indicators are chosen.
