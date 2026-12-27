# Glossary: market term, meaning, computer science view
Working definitions, not yet checked against official sources.

| Term | Precise meaning | CS view |
|---|---|---|
| Order book | Unfilled buy and sell orders, matched by price, then time | Two priority queues |
| Candle (OHLCV) | Open, high, low, close and volume for a period | Reduce over a time window |
| Strategy | A rule turning past data into a position | Function of state |
| Backtest | Replaying history through that rule | Event-driven simulation |
| Look-ahead bias | Using data not yet available at decision time | Causality violation |
| Overfitting | Tuning a rule to past noise | Passing the tests by hardcoding them |
| Slippage | Expected price minus actual fill price, in the unfavourable direction | Latency and contention cost |
