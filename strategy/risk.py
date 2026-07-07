"""
AI Crypto Trading Bot V2
Risk Management
"""

from config import (
    START_BALANCE,
    RISK_PERCENT,
    STOP_LOSS_ATR,
    TAKE_PROFIT_ATR
)


class RiskManager:

    def __init__(self, balance=START_BALANCE):
        self.balance = balance

    def update_balance(self, balance):
        self.balance = balance

    def risk_amount(self):
        """
        Maximum money to risk per trade.
        """
        return self.balance * (RISK_PERCENT / 100)

    def calculate_position_size(self, entry_price, stop_loss):

        risk = abs(entry_price - stop_loss)

        if risk == 0:
            return 0

        qty = self.risk_amount() / risk

        return round(qty, 6)

    def calculate_stop_loss(self, entry_price, atr):

        return round(
            entry_price - (atr * STOP_LOSS_ATR),
            2
        )

    def calculate_take_profit(self, entry_price, atr):

        return round(
            entry_price + (atr * TAKE_PROFIT_ATR),
            2
        )

    def calculate_trade(self, entry_price, atr):

        stop_loss = self.calculate_stop_loss(
            entry_price,
            atr
        )

        take_profit = self.calculate_take_profit(
            entry_price,
            atr
        )

        quantity = self.calculate_position_size(
            entry_price,
            stop_loss
        )

        reward = take_profit - entry_price

        risk = entry_price - stop_loss

        rr = round(reward / risk, 2)

        return {

            "entry": entry_price,

            "quantity": quantity,

            "stop_loss": stop_loss,

            "take_profit": take_profit,

            "risk_reward": rr

        }