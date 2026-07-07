"""
AI Crypto Trading Bot V2
Professional Backtesting Engine
"""

import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import SYMBOL, TIMEFRAME
from data.market import get_candles
from strategy.indicators import calculate_indicators
from strategy.signals import generate_signal
from strategy.risk import RiskManager


def run_backtest():

    START_BALANCE = 10000

    balance = START_BALANCE

    risk = RiskManager(balance)

    position = None

    equity = []

    trades = []

    wins = 0

    losses = 0

    df = get_candles(SYMBOL, TIMEFRAME)

    df = calculate_indicators(df)

    for i in range(200, len(df)):

        current = df.iloc[:i]

        candle = current.iloc[-1]

        signal = generate_signal(current)

        price = candle["close"]

        atr = candle["ATR"]

        # BUY
        if signal == "BUY" and position is None:

            trade = risk.calculate_trade(price, atr)

            position = trade

            continue

        # SELL
        if signal == "SELL" and position is not None:

            profit = (

                price -

                position["entry"]

            ) * position["quantity"]

            balance += profit

            equity.append(balance)

            trades.append(profit)

            if profit > 0:

                wins += 1

            else:

                losses += 1

            risk.update_balance(balance)

            position = None

    print("=" * 60)

    print("BACKTEST RESULT")

    print("=" * 60)

    print(f"Initial Balance : ${START_BALANCE:.2f}")

    print(f"Final Balance   : ${balance:.2f}")

    print(f"Net Profit      : ${balance-START_BALANCE:.2f}")

    print(f"Trades          : {len(trades)}")

    print(f"Wins            : {wins}")

    print(f"Losses          : {losses}")

    if trades:

        print(f"Win Rate        : {(wins/len(trades))*100:.2f}%")

        print(f"Average Trade   : ${sum(trades)/len(trades):.2f}")

        print(f"Best Trade      : ${max(trades):.2f}")

        print(f"Worst Trade     : ${min(trades):.2f}")

    if equity:

        peak = equity[0]

        max_drawdown = 0

        for value in equity:

            if value > peak:

                peak = value

            dd = (peak - value)

            if dd > max_drawdown:

                max_drawdown = dd

        print(f"Max Drawdown    : ${max_drawdown:.2f}")

    print("=" * 60)


if __name__ == "__main__":

    run_backtest()