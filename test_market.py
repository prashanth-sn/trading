from data.market import get_candles
from config import SYMBOL, TIMEFRAME

df = get_candles(SYMBOL, TIMEFRAME)

print(df.head())

print()

print(df.tail())