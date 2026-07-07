"""
AI Crypto Trading Bot V2
Professional Dashboard
"""

import os
import sys

# -------------------------
# Project Path
# -------------------------

PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

# -------------------------
# Imports
# -------------------------

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from streamlit_autorefresh import st_autorefresh

from broker.binance import get_price
from config import SYMBOL, TIMEFRAME
from database.database import Database
from data.market import get_candles
from strategy.indicators import calculate_indicators

# -------------------------
# Streamlit Page
# -------------------------

st.set_page_config(
    page_title="AI Crypto Trading Bot V2",
    page_icon="📈",
    layout="wide"
)

# Refresh every 5 seconds
st_autorefresh(interval=5000, key="refresh")

# -------------------------
# Database
# -------------------------

db = Database()

# -------------------------
# Market Data
# -------------------------

price = get_price(SYMBOL)

candles = get_candles(
    SYMBOL,
    TIMEFRAME,
    limit=150
)

candles = calculate_indicators(candles)

# -------------------------
# Trade Data
# -------------------------

trades = db.get_trades()

trade_df = pd.DataFrame(
    trades,
    columns=[
        "ID",
        "Time",
        "Symbol",
        "Side",
        "Entry",
        "Exit",
        "Quantity",
        "Profit",
        "Balance"
    ]
)

profit = db.total_profit()
total = db.total_trades()
win_rate = db.win_rate()
balance = 10000 + profit

# -------------------------
# Title
# -------------------------

st.title("📈 AI Crypto Trading Bot V2")

# -------------------------
# Metrics
# -------------------------

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "BTC Price",
    f"${price:,.2f}"
)

col2.metric(
    "Balance",
    f"${balance:,.2f}"
)

col3.metric(
    "Total Profit",
    f"${profit:,.2f}"
)

col4.metric(
    "Win Rate",
    f"{win_rate:.2f}%"
)

st.divider()

# -------------------------
# Candlestick Chart
# -------------------------

st.subheader("📈 Live Market")

fig = go.Figure()

fig.add_trace(
    go.Candlestick(
        x=candles["timestamp"],
        open=candles["open"],
        high=candles["high"],
        low=candles["low"],
        close=candles["close"],
        name="BTC"
    )
)

fig.add_trace(
    go.Scatter(
        x=candles["timestamp"],
        y=candles["EMA20"],
        mode="lines",
        name="EMA20"
    )
)

fig.add_trace(
    go.Scatter(
        x=candles["timestamp"],
        y=candles["EMA50"],
        mode="lines",
        name="EMA50"
    )
)

fig.add_trace(
    go.Scatter(
        x=candles["timestamp"],
        y=candles["EMA200"],
        mode="lines",
        name="EMA200"
    )
)

fig.update_layout(
    template="plotly_dark",
    height=700,
    xaxis_rangeslider_visible=False,
    title=f"{SYMBOL} ({TIMEFRAME})"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()

# -------------------------
# Latest Indicators
# -------------------------

latest = candles.iloc[-1]

col5, col6, col7, col8 = st.columns(4)

col5.metric("RSI", f"{latest['RSI']:.2f}")
col6.metric("MACD", f"{latest['MACD']:.2f}")
col7.metric("ATR", f"{latest['ATR']:.2f}")
col8.metric("Trades", total)

st.divider()

# -------------------------
# Trade History
# -------------------------

st.subheader("📋 Trade History")

if len(trade_df):

    st.dataframe(
        trade_df,
        use_container_width=True,
        hide_index=True
    )

else:

    st.info("No trades have been executed yet.")