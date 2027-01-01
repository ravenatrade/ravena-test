indicator("Buy the dip", overlay=False)
# Buy when RSI(14) turns up through 30. Sell when it falls back below 60.
# Change the numbers in Script parameters, or edit the rules below.
rsi_length = input("RSI length", 14, min=1)
buy_level = input("Buy level", 30)
sell_level = input("Sell level", 60)

v_rsi = ta.rsi(df.close, rsi_length)

buy = ta.crossover(v_rsi, buy_level)
sell = ta.crossunder(v_rsi, sell_level)

plot(buy.astype(float), "Buy signal", color="#22a67c", style="columns")
plot(sell.astype(float), "Sell signal", color="#F0566A", style="columns")
marker(buy, "B", position="below", shape="arrowUp")
marker(sell, "S", position="above", shape="arrowDown")
plot(v_rsi, "rsi(14)")
