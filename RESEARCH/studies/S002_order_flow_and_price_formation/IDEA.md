# The idea (owner's thoughts, reworded by the assistant)

An online stock market is, at its core, a matching system for buyers and sellers. Each price is the result of a trade between two orders.
Most people study the history of the last traded price (LTP): charts, crossovers, patterns. That record is what is left after the
matching has happened, so it may be stale and incomplete. Patterns found in it work sometimes and fail sometimes.
The mechanism underneath is the behaviour of traders: who wants to buy or sell, how much, at what price and how urgently.
If we can estimate the trades that are about to happen, we can forecast price. So we should study every available input and output of
the market, not only LTP.

# Assessment

## Supported
- Price does come from order matching (price first, then time, in the continuous session).
- LTP and candles drop information: order sizes, waiting orders, cancellations, which side was in a hurry.
- Order-book imbalance and order flow are an established research area (market microstructure).
  Lead to check (unverified): Cont, Kukanov, Stoikov, "The price impact of order book events", 2014.

## Where it can be wrong
- LTP is the price of the single latest trade, not an average. The average traded price is a separate field.
- Seeing trades that happened is not knowing trades that will happen. The forecast step is the hard part.
- The book is partial: untriggered stop orders and hidden quantity are not shown, and shown orders can be cancelled.
- News and outside events change what traders want before any order appears.
- Order-flow signals are likely short-lived. Costs and a home internet connection may eat the gain. Faster firms compete for it.
- "Charts are useless" is too strong. Momentum over months has published evidence (lead, unverified: Jegadeesh and Titman, 1993).
