"""
AI Crypto Trading Bot V3
Professional Signal Engine
"""


def generate_signal(df):
    """
    Generate BUY / SELL / HOLD signal using a weighted score.
    """

    latest = df.iloc[-1]

    score = 0
    reasons = []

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

    atr = latest["ATR"]
    adx = latest["ADX"]

    # ---------------------------------
    # ADX (15 points)
    # ---------------------------------

    if adx >= 25:
        score += 15
        reasons.append("Strong trend (ADX)")

    elif adx < 20:
        score -= 10
        reasons.append("Weak trend (ADX)")

    # ---------------------------------
    # Trend (30 points)
    # ---------------------------------

    if close > ema200:
        score += 10
        reasons.append("Price above EMA200")

    if ema20 > ema50:
        score += 10
        reasons.append("EMA20 above EMA50")

    if ema50 > ema200:
        score += 10
        reasons.append("EMA50 above EMA200")

    # ---------------------------------
    # MACD (20 points)
    # ---------------------------------

    if macd > macd_signal:
        score += 20
        reasons.append("MACD bullish")

    # ---------------------------------
    # RSI (15 points)
    # ---------------------------------

    if 45 <= rsi <= 65:
        score += 15
        reasons.append("Healthy RSI")

    elif rsi > 75:
        score -= 15
        reasons.append("Overbought RSI")

    elif rsi < 25:
        score += 10
        reasons.append("Oversold RSI")

    # ---------------------------------
    # Volume (15 points)
    # ---------------------------------

    if volume > avg_volume:
        score += 15
        reasons.append("High volume")

    # ---------------------------------
    # ATR (10 points)
    # ---------------------------------

    if atr > 0:
        score += 10
        reasons.append("Healthy volatility")

    # ---------------------------------
    # Bollinger Bands (10 points)
    # ---------------------------------

    if close <= bb_lower:
        score += 10
        reasons.append("Near lower Bollinger Band")

    elif close >= bb_upper:
        score -= 10
        reasons.append("Near upper Bollinger Band")

    # ---------------------------------
    # Final Decision
    # ---------------------------------

    if score >= 70:
        signal = "BUY"

    elif score <= 30:
        signal = "SELL"

    else:
        signal = "HOLD"

    return {
        "signal": signal,
        "score": score,
        "reasons": reasons
    }