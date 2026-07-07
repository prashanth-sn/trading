import pandas as pd
import numpy as np


# ===============================
# EMA
# ===============================

def ema(series, period):
    return series.ewm(span=period, adjust=False).mean()


# ===============================
# RSI
# ===============================

def rsi(series, period=14):

    delta = series.diff()

    gain = delta.where(delta > 0, 0)

    loss = -delta.where(delta < 0, 0)

    avg_gain = gain.rolling(period).mean()

    avg_loss = loss.rolling(period).mean()

    rs = avg_gain / avg_loss

    return 100 - (100 / (1 + rs))


# ===============================
# MACD
# ===============================

def macd(series):

    ema12 = ema(series, 12)
    ema26 = ema(series, 26)

    macd_line = ema12 - ema26

    signal = ema(macd_line, 9)

    histogram = macd_line - signal

    return macd_line, signal, histogram


# ===============================
# ATR
# ===============================

def atr(df, period=14):

    high_low = df["high"] - df["low"]

    high_close = abs(df["high"] - df["close"].shift())

    low_close = abs(df["low"] - df["close"].shift())

    tr = pd.concat(
        [high_low, high_close, low_close],
        axis=1
    ).max(axis=1)

    return tr.rolling(period).mean()


# ===============================
# ADX (Simplified)
# ===============================

def adx(df, period=14):

    atr_value = atr(df, period)

    up_move = df["high"].diff()

    down_move = -df["low"].diff()

    plus_dm = np.where(
        (up_move > down_move) & (up_move > 0),
        up_move,
        0
    )

    minus_dm = np.where(
        (down_move > up_move) & (down_move > 0),
        down_move,
        0
    )

    plus_di = (
        pd.Series(plus_dm).rolling(period).mean()
        / atr_value
    ) * 100

    minus_di = (
        pd.Series(minus_dm).rolling(period).mean()
        / atr_value
    ) * 100

    dx = (
        abs(plus_di - minus_di)
        /
        (plus_di + minus_di)
    ) * 100

    return dx.rolling(period).mean()


# ===============================
# Bollinger Bands
# ===============================

def bollinger(series, period=20):

    middle = series.rolling(period).mean()

    std = series.rolling(period).std()

    upper = middle + (2 * std)

    lower = middle - (2 * std)

    return upper, middle, lower


# ===============================
# Calculate Indicators
# ===============================

def calculate_indicators(df):

    df["EMA20"] = ema(df["close"], 20)

    df["EMA50"] = ema(df["close"], 50)

    df["EMA200"] = ema(df["close"], 200)

    df["RSI"] = rsi(df["close"])

    macd_line, signal, hist = macd(df["close"])

    df["MACD"] = macd_line

    df["MACD_SIGNAL"] = signal

    df["MACD_HIST"] = hist

    df["ATR"] = atr(df)

    df["ADX"] = adx(df)

    upper, middle, lower = bollinger(df["close"])

    df["BB_UPPER"] = upper

    df["BB_MIDDLE"] = middle

    df["BB_LOWER"] = lower

    df.dropna(inplace=True)

    df.reset_index(drop=True, inplace=True)

    return df