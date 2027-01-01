# Method

- **Market:** SOLUSDT spot, 4h candles
- **Period:** 2025-11-10 12:00 UTC to 2026-08-31 00:00 UTC, 1762 closed candles
- **Costs:** 0.04% fee and 0.02% slippage for each side
- **Fills:** a signal is known when its candle closes, and is filled at the open of the next one
- **Long entry:** `{"enabled":true,"op":"above","level":0.5,"left":"plot:0","right":"level"}`
- **Long exit:** `{"enabled":true,"op":"above","level":0.5,"left":"plot:1","right":"level"}`

How RAVENA counts a backtest: https://ravena.trade/methodology
