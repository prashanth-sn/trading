"""
Equity Curve Builder
"""


def build_equity_curve(trades, starting_balance=10000):

    balance = starting_balance

    equity = []

    for trade in trades:

        balance += trade["profit"]

        equity.append(balance)

    return equity
def max_drawdown(equity):

    peak = equity[0]

    max_dd = 0

    for value in equity:

        if value > peak:
            peak = value

        drawdown = (peak - value) / peak * 100

        if drawdown > max_dd:
            max_dd = drawdown

    return round(max_dd, 2)