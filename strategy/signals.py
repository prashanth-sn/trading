"""
AI Crypto Trading Bot V2
Trading Signal Engine
"""


def generate_signal(df):

    """
    Generate BUY / SELL / HOLD signal
    using the latest candle.
    """

    latest = df.iloc[-1]

    close = latest["close"]

    ema20 = latest["EMA20"]

    ema50 = latest["EMA50"]

    ema200 = latest["EMA200"]

    rsi = latest["RSI"]

    macd = latest["MACD"]

    macd_signal = latest["MACD_SIGNAL"]

    bb_upper = latest["BB_UPPER"]

    bb_lower = latest["BB_LOWER"]

    volume = latest["volume"]

    avg_volume = df["volume"].rolling(20).mean().iloc[-1]

    # =============================
    # BUY CONDITIONS
    # =============================

    buy = (

        close > ema200 and

        ema20 > ema50 and

        macd > macd_signal and

        40 <= rsi <= 65 and

        volume > avg_volume

    )

    # =============================
    # SELL CONDITIONS
    # =============================

    sell = (

        close < ema200 and

        ema20 < ema50 and

        macd < macd_signal and

        rsi > 35

    )

    # =============================
    # OVERBOUGHT
    # =============================

    if close >= bb_upper:

        return "SELL"

    # =============================
    # OVERSOLD
    # =============================

    if close <= bb_lower:

        return "BUY"

    # =============================
    # MAIN SIGNAL
    # =============================

    if buy:

        return "BUY"

    if sell:

        return "SELL"

    return "HOLD"