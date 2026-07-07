"""
AI Crypto Trading Bot V3
Main Application
"""

import time
import os

print("Running:", os.path.abspath(__file__))
from datetime import datetime

from config import SYMBOL, TIMEFRAME

from broker.binance import get_price
from data.market import get_candles

from strategy.indicators import calculate_indicators
from strategy.signals import generate_signal
from strategy.risk import RiskManager

from paper.paper import PaperTrader
from database.database import Database

from utils.telegram import (
    send_buy_alert,
    send_sell_alert,
    send_error
)

# =====================================================
# INITIALIZE
# =====================================================

db = Database()

trader = PaperTrader()

risk = RiskManager(trader.balance)

print("=" * 60)
print("        AI CRYPTO TRADING BOT V3")
print("=" * 60)

# =====================================================
# MAIN LOOP
# =====================================================

while True:

    try:

        # ---------------------------------------------
        # Live Price
        # ---------------------------------------------

        price = get_price(SYMBOL)

        # Update trailing stop

        trader.update_trailing_stop(price)

        # Move stop-loss to break-even

        trader.move_to_break_even(price)

        # ---------------------------------------------
        # Download Candles
        # ---------------------------------------------

        df = get_candles(
            SYMBOL,
            TIMEFRAME
        )

        df = calculate_indicators(df)

        latest = df.iloc[-1]

        # ---------------------------------------------
        # Generate Signal
        # ---------------------------------------------

        result = generate_signal(df)

        signal = result["signal"]

        score = result["score"]

        reasons = result["reasons"]

        # ---------------------------------------------
        # Save Latest Market Status
        # ---------------------------------------------

        db.update_status(

            datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            ),

            SYMBOL,

            float(price),

            signal,

            score,

            reasons

        )

        # ---------------------------------------------
        # Console Output
        # ---------------------------------------------

        print()

        print("=" * 60)

        print(datetime.now())

        print("=" * 60)

        print(f"Price : {price:.2f}")

        print(f"Signal : {signal}")

        print(f"Confidence : {score}/100")

        print()

        print("Reasons")

        for reason in reasons:

            print(f"✔ {reason}")

        print()

        print(f"EMA20  : {latest['EMA20']:.2f}")

        print(f"EMA50  : {latest['EMA50']:.2f}")

        print(f"EMA200 : {latest['EMA200']:.2f}")

        print(f"RSI    : {latest['RSI']:.2f}")

        print(f"MACD   : {latest['MACD']:.2f}")

        print(f"ATR    : {latest['ATR']:.2f}")

        print(f"Balance : ${trader.balance:.2f}")

        # ---------------------------------------------
        # Check Stop Loss / Take Profit
        # ---------------------------------------------

        trader.check_exit(

            latest["high"],

            latest["low"]

        )
                # ---------------------------------------------
        # BUY
        # ---------------------------------------------

        if signal == "BUY" and trader.position is None:

            risk.update_balance(trader.balance)

            trade = risk.calculate_trade(
                price,
                latest["ATR"]
            )

            trader.buy(
                price=price,
                quantity=trade["quantity"],
                stop_loss=trade["stop_loss"],
                take_profit=trade["take_profit"]
            )

            send_buy_alert(
                SYMBOL,
                price,
                score,
                trade["stop_loss"],
                trade["take_profit"],
                trader.balance
            )

        # ---------------------------------------------
        # SELL
        # ---------------------------------------------

        elif signal == "SELL" and trader.position is not None:

            profit = trader.unrealized_profit(price)

            trader.sell(price)

            send_sell_alert(
                SYMBOL,
                price,
                profit,
                trader.balance
            )

        # ---------------------------------------------
        # Statistics
        # ---------------------------------------------

        print()

        print("Current Statistics")

        stats = trader.stats()

        print(f"Balance : ${stats['balance']:.2f}")
        print(f"Wins    : {stats['wins']}")
        print(f"Losses  : {stats['losses']}")
        print(f"WinRate : {stats['win_rate']:.2f}%")
        print(f"Profit  : ${stats['profit']:.2f}")
        print(f"Position: {stats['position']}")

        if trader.position is not None:

            unrealized = trader.unrealized_profit(price)

            print(f"Open P/L : ${unrealized:.2f}")
            print(f"Stop Loss: ${trader.stop_loss:.2f}")
            print(f"Take Profit: ${trader.take_profit:.2f}")

        print()

        print("Waiting 60 seconds...")
        print("=" * 60)

        time.sleep(60)

    except KeyboardInterrupt:

        print("\nBot stopped.")

        break

    except Exception as e:

        print("\nERROR")
        print(e)

        send_error(str(e))

        time.sleep(30)
        print(f"ADX    : {latest['ADX']:.2f}")