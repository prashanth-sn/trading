"""
AI Crypto Trading Bot V2
Professional Dashboard
"""

import os
import sys

# --------------------------------------------------
# Project Root
# --------------------------------------------------

PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

# --------------------------------------------------
# Imports
# --------------------------------------------------

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from streamlit_autorefresh import st_autorefresh

from config import SYMBOL, TIMEFRAME
from broker.binance import get_price
from data.market import get_candles
from strategy.indicators import calculate_indicators
from database.database import Database

# --------------------------------------------------
# Streamlit Config
# --------------------------------------------------

st.set_page_config(
    page_title="AI Crypto Trading Bot",
    page_icon="📈",
    layout="wide"
)

st_autorefresh(
    interval=5000,
    key="dashboard_refresh"
)

# --------------------------------------------------
# Database
# --------------------------------------------------

db = Database()

# --------------------------------------------------
# Load Data
# --------------------------------------------------
# --------------------------------------
# Current Market Status
# --------------------------------------

status = db.get_status()

price = get_price(SYMBOL)

candles = get_candles(
    SYMBOL,
    TIMEFRAME,
    limit=150
)

candles = calculate_indicators(candles)

latest = candles.iloc[-1]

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

# --------------------------------------------------
# Header
# --------------------------------------------------

st.title("📈 AI Crypto Trading Bot V2")

st.caption("Live Paper Trading Dashboard")

# --------------------------------------------------
# Top Metrics
# --------------------------------------------------

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "BTC Price",
    f"${price:,.2f}"
)

c2.metric(
    "Balance",
    f"${balance:,.2f}"
)

c3.metric(
    "Profit",
    f"${profit:,.2f}"
)

c4.metric(
    "Win Rate",
    f"{win_rate:.2f}%"
)

st.divider()

# --------------------------------------------------
# Candlestick Chart
# --------------------------------------------------
# --------------------------------------------------
# AI Signal Panel
# --------------------------------------------------

st.subheader("🧠 Trading Signal")

if status:

    signal = status[4]
    score = status[5]
    reasons = status[6]

    c1, c2 = st.columns(2)

    with c1:

        st.metric(
            "Current Signal",
            signal
        )

    with c2:

        st.metric(
            "Confidence",
            f"{score}/100"
        )

    st.markdown("### Reasons")

    for reason in reasons.split("\n"):

        st.success(reason)

else:

    st.warning("No market status available yet.")

st.divider()
st.subheader("📊 Live Market")

fig = go.Figure()

fig.add_trace(
    go.Candlestick(
        x=candles["timestamp"],
        open=candles["open"],
        high=candles["high"],
        low=candles["low"],
        close=candles["close"],
        name="Candles"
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

    height=650,

    title=f"{SYMBOL} ({TIMEFRAME})",

    xaxis_rangeslider_visible=False,

    legend=dict(
        orientation="h"
    )

)

st.plotly_chart(

    fig,

    use_container_width=True,

    key="candlestick"

)

st.divider()
# --------------------------------------------------
# RSI Chart
# --------------------------------------------------

st.subheader("📉 Relative Strength Index (RSI)")

rsi_fig = go.Figure()

rsi_fig.add_trace(
    go.Scatter(
        x=candles["timestamp"],
        y=candles["RSI"],
        mode="lines",
        name="RSI",
        line=dict(color="cyan")
    )
)

rsi_fig.add_hline(
    y=70,
    line_dash="dash",
    line_color="red"
)

rsi_fig.add_hline(
    y=30,
    line_dash="dash",
    line_color="green"
)

rsi_fig.update_layout(
    template="plotly_dark",
    height=280,
    margin=dict(l=20, r=20, t=40, b=20),
    yaxis_title="RSI"
)

st.plotly_chart(
    rsi_fig,
    use_container_width=True,
    key="rsi_chart"
)

st.divider()
# --------------------------------------------------
# MACD Chart
# --------------------------------------------------

st.subheader("📊 MACD")

macd_fig = go.Figure()

macd_fig.add_trace(
    go.Scatter(
        x=candles["timestamp"],
        y=candles["MACD"],
        mode="lines",
        name="MACD"
    )
)

macd_fig.add_trace(
    go.Scatter(
        x=candles["timestamp"],
        y=candles["MACD_SIGNAL"],
        mode="lines",
        name="Signal"
    )
)

macd_fig.update_layout(
    template="plotly_dark",
    height=280,
    margin=dict(l=20, r=20, t=40, b=20)
)

st.plotly_chart(
    macd_fig,
    use_container_width=True,
    key="macd_chart"
)

st.divider()
# --------------------------------------------------
# Volume Chart
# --------------------------------------------------

st.subheader("📈 Trading Volume")

volume_fig = go.Figure()

volume_fig.add_trace(
    go.Bar(
        x=candles["timestamp"],
        y=candles["volume"],
        name="Volume"
    )
)

volume_fig.update_layout(
    template="plotly_dark",
    height=280,
    margin=dict(l=20, r=20, t=40, b=20)
)

st.plotly_chart(
    volume_fig,
    use_container_width=True,
    key="volume_chart"
)

st.divider()
# --------------------------------------------------
# Latest Indicators
# --------------------------------------------------

st.subheader("📊 Latest Indicators")

c5, c6, c7, c8 = st.columns(4)

c5.metric(
    "RSI",
    f"{latest['RSI']:.2f}"
)

c6.metric(
    "MACD",
    f"{latest['MACD']:.2f}"
)

c7.metric(
    "ATR",
    f"{latest['ATR']:.2f}"
)

c8.metric(
    "Total Trades",
    total
)

st.divider()
# --------------------------------------------------
# Trade History
# --------------------------------------------------

st.subheader("📋 Trade History")

if not trade_df.empty:

    st.dataframe(
        trade_df,
        use_container_width=True,
        hide_index=True
    )

else:

    st.info("No trades have been executed yet.")

st.divider()
# --------------------------------------------------
# Equity Curve
# --------------------------------------------------

st.subheader("📈 Equity Curve")

equity_fig = go.Figure()

if not trade_df.empty:

    equity_fig.add_trace(

        go.Scatter(

            x=trade_df["Time"],

            y=trade_df["Balance"],

            mode="lines+markers",

            name="Balance"

        )

    )

    equity_fig.update_layout(

        template="plotly_dark",

        height=350,

        xaxis_title="Time",

        yaxis_title="Balance ($)"

    )

    st.plotly_chart(

        equity_fig,

        use_container_width=True,

        key="equity_chart"

    )

else:

    st.info("No equity data available.")

st.divider()
# --------------------------------------------------
# Account Summary
# --------------------------------------------------

st.subheader("💰 Account Summary")

wins = len(trade_df[trade_df["Profit"] > 0])

losses = len(trade_df[trade_df["Profit"] <= 0])

average_profit = 0

if total > 0:

    average_profit = profit / total

col1, col2, col3 = st.columns(3)

col1.metric(

    "Winning Trades",

    wins

)

col2.metric(

    "Losing Trades",

    losses

)

col3.metric(

    "Average Profit",

    f"${average_profit:.2f}"

)

st.divider()
# --------------------------------------------------
# Position Status
# --------------------------------------------------

st.subheader("🟢 Position Status")

if total == 0:

    st.warning("No position history.")

else:

    last_trade = trade_df.iloc[0]

    st.success(

        f"Last Trade : {last_trade['Side']} | "

        f"Profit : ${last_trade['Profit']:.2f}"

    )

st.divider()
# --------------------------------------------------
# Footer
# --------------------------------------------------

st.caption("AI Crypto Trading Bot V2")

st.caption("Dashboard refreshes automatically every 5 seconds.")
import plotly.express as px

summary = trade_summary(trades)

pie = px.pie(

    values=[

        summary["wins"],

        summary["losses"]

    ],

    names=[

        "Wins",

        "Losses"

    ],

    title="Trade Distribution"

)

st.plotly_chart(
    pie,
    use_container_width=True,
    key="trade_distribution_pie"
)