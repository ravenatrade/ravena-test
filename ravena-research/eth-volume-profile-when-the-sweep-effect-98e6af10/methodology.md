# Method

- Days change at midnight UTC and only complete days count. Five-minute candles, all of them closed.
- A case is the first candle of the day above yesterday’s high, if it closes below that high and still above the top of value.
- It counts as a return when price touches the top of value within the next 12 candles. The candle of the sweep itself never counts.
- Every case is compared with moments before a sweep that stood about as far above the same line, measured in yesterday’s average candle.
- The range of the difference comes from drawing whole weeks again, 1,000 times.

- Coin: ETH, 5m candles
- 51840 closed candles, 2026-07-05 08:30 UTC to 2027-01-01 08:25 UTC
- Source: Binance futures
- Settings of this run: Days 180. Where a rule above names a number, these settings count.
