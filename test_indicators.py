from config import SYMBOL, TIMEFRAME

from data.market import get_candles
from strategy.indicators import calculate_indicators

df = get_candles(SYMBOL, TIMEFRAME)

df = calculate_indicators(df)

print(df.tail())