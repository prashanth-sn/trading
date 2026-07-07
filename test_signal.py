from config import SYMBOL, TIMEFRAME

from data.market import get_candles

from strategy.indicators import calculate_indicators

from strategy.signals import generate_signal


df = get_candles(
    SYMBOL,
    TIMEFRAME
)

df = calculate_indicators(df)

signal = generate_signal(df)

print("Signal:", signal)

print()

print(df.tail(1))