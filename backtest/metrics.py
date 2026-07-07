"""
Professional Backtesting Metrics
"""


def performance_metrics(trades):

    if not trades:
        return {
            "total_trades": 0,
            "wins": 0,
            "losses": 0,
            "win_rate": 0,
            "net_profit": 0,
            "average_profit": 0,
            "profit_factor": 0,
            "average_win": 0,
            "average_loss": 0,
            "largest_win": 0,
            "largest_loss": 0
        }

    profits = [trade["profit"] for trade in trades]

    wins = [p for p in profits if p > 0]
    losses = [p for p in profits if p <= 0]

    total = len(profits)

    total_profit = sum(wins)
    total_loss = abs(sum(losses))

    net_profit = sum(profits)

    win_rate = (len(wins) / total) * 100

    average_profit = net_profit / total

    average_win = total_profit / len(wins) if wins else 0

    average_loss = total_loss / len(losses) if losses else 0

    profit_factor = (
        total_profit / total_loss
        if total_loss > 0
        else float("inf")
    )

    return {

        "total_trades": total,

        "wins": len(wins),

        "losses": len(losses),

        "win_rate": round(win_rate, 2),

        "net_profit": round(net_profit, 2),

        "average_profit": round(average_profit, 2),

        "profit_factor": round(profit_factor, 2),

        "average_win": round(average_win, 2),

        "average_loss": round(average_loss, 2),

        "largest_win": round(max(wins), 2) if wins else 0,

        "largest_loss": round(min(losses), 2) if losses else 0

    }