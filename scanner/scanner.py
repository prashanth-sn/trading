"""
Multi-Coin Scanner
"""

from scanner.coins import COINS
from data.market import get_candles
from strategy.indicators import calculate_indicators
from strategy.signals import generate_signal
from config import TIMEFRAME


def scan_market():

    results = []

    for symbol in COINS:

        try:

            df = get_candles(symbol, TIMEFRAME)

            df = calculate_indicators(df)

            result = generate_signal(df)

            latest = df.iloc[-1]

            results.append({
                "symbol": symbol,
                "price": float(latest["close"]),
                "signal": result["signal"],
                "score": result["score"]
            })

        except Exception as e:

            print(f"{symbol}: {e}")

    return results