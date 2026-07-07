"""
Professional Backtest Report
"""

from backtest.metrics import performance_metrics
from backtest.equity import build_equity_curve, max_drawdown


def generate_report(trades, starting_balance=10000):

    metrics = performance_metrics(trades)

    equity = build_equity_curve(
        trades,
        starting_balance
    )

    if equity:
        metrics["ending_balance"] = round(equity[-1], 2)
        metrics["max_drawdown"] = max_drawdown(equity)
    else:
        metrics["ending_balance"] = starting_balance
        metrics["max_drawdown"] = 0

    return metrics
