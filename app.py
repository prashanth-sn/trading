"""
AI Crypto Trading Bot V2
Main Application
"""

import time
from datetime import datetime

from config import SYMBOL, TIMEFRAME

from broker.binance import get_price
from data.market import get_candles

from strategy.indicators import calculate_indicators
from strategy.signals import generate_signal
from strategy.risk import RiskManager

from paper.paper import PaperTrader
from database.database import Database


# ==========================================
# Initialize
# ==========================================

db = Database()

trader = PaperTrader()

risk = RiskManager(trader.balance)


print("=" * 60)
print("      AI CRYPTO TRADING BOT V2")
print("=" * 60)


# ==========================================
# Main Loop
# ==========================================

while True:

    try:

        # ----------------------------------
        # Download market data
        # ----------------------------------

        price = get_price(SYMBOL)

        df = get_candles(SYMBOL, TIMEFRAME)

        df = calculate_indicators(df)

        latest = df.iloc[-1]

        # ----------------------------------
        # Generate signal
        # ----------------------------------

        signal = generate_signal(df)

        print("\n" + "=" * 60)

        print(datetime.now())

        print("=" * 60)

        print(f"Price : {price:.2f}")

        print(f"Signal : {signal}")

        print(f"EMA20 : {latest['EMA20']:.2f}")

        print(f"EMA50 : {latest['EMA50']:.2f}")

        print(f"EMA200 : {latest['EMA200']:.2f}")

        print(f"RSI : {latest['RSI']:.2f}")

        print(f"MACD : {latest['MACD']:.2f}")

        print(f"ATR : {latest['ATR']:.2f}")

        print(f"Balance : ${trader.balance:.2f}")

        # ----------------------------------
        # Check SL / TP
        # ----------------------------------

        trader.check_exit(

            latest["high"],

            latest["low"]

        )

        # ----------------------------------
        # BUY
        # ----------------------------------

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

        # ----------------------------------
        # SELL
        # ----------------------------------

        elif signal == "SELL" and trader.position is not None:

            trader.sell(price)

        # ----------------------------------

        print()

        print("Current Stats")

        print(trader.stats())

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

        time.sleep(30)