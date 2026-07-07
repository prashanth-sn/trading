from backtest.equity import build_equity_curve, max_drawdown

trades = [

    {"profit": 120},

    {"profit": -50},

    {"profit": 80},

    {"profit": -20},

    {"profit": 60}

]

curve = build_equity_curve(trades)

print("\nEquity Curve")

for balance in curve:

    print(balance)

print()

print(f"Maximum Drawdown: {max_drawdown(curve)}%")