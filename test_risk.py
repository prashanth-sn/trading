from strategy.risk import RiskManager

risk = RiskManager(balance=10000)

trade = risk.calculate_trade(
    entry_price=63000,
    atr=250
)

print(trade)