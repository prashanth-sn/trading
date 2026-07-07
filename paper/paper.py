"""
AI Crypto Trading Bot V3
Professional Paper Trading Engine
"""

import csv
import json
import os
from datetime import datetime

ACCOUNT_FILE = "storage/account.json"
TRADE_FILE = "storage/trades.csv"


class PaperTrader:

    def __init__(self, start_balance=10000):

        if not os.path.exists("storage"):
            os.makedirs("storage")

        if os.path.exists(ACCOUNT_FILE):

            with open(ACCOUNT_FILE, "r") as f:
                self.account = json.load(f)

        else:

            self.account = {

                "balance": start_balance,

                "position": None,

                "entry_price": 0,

                "quantity": 0,

                "stop_loss": 0,

                "take_profit": 0,

                "highest_price": 0,

                "entry_time": "",

                "wins": 0,

                "losses": 0,

                "total_profit": 0

            }

            self.save()

        if not os.path.exists(TRADE_FILE):

            with open(TRADE_FILE, "w", newline="") as f:

                writer = csv.writer(f)

                writer.writerow([
                    "Time",
                    "Side",
                    "Entry",
                    "Exit",
                    "Quantity",
                    "Profit",
                    "Balance"
                ])

    # ===================================================
    # Save Account
    # ===================================================

    def save(self):

        with open(ACCOUNT_FILE, "w") as f:

            json.dump(
                self.account,
                f,
                indent=4
            )

    # ===================================================
    # Properties
    # ===================================================

    @property
    def balance(self):

        return self.account["balance"]

    @property
    def position(self):

        return self.account["position"]

    @property
    def entry_price(self):

        return self.account["entry_price"]

    @property
    def stop_loss(self):

        return self.account["stop_loss"]

    @property
    def take_profit(self):

        return self.account["take_profit"]

    # ===================================================
    # BUY
    # ===================================================

    def buy(

        self,

        price,

        quantity,

        stop_loss,

        take_profit

    ):

        if self.account["position"] is not None:

            print("Already in a trade.")

            return

        self.account["position"] = "LONG"

        self.account["entry_price"] = price

        self.account["quantity"] = quantity

        self.account["stop_loss"] = stop_loss

        self.account["take_profit"] = take_profit

        self.account["highest_price"] = price

        self.account["entry_time"] = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        self.save()

        print("\nBUY EXECUTED")

        print(f"Entry       : {price:.2f}")

        print(f"Quantity    : {quantity:.6f}")

        print(f"Stop Loss   : {stop_loss:.2f}")

        print(f"Take Profit : {take_profit:.2f}")

    # ===================================================
    # Trailing Stop
    # ===================================================

    def update_trailing_stop(

        self,

        current_price,

        trail_percent=1.0

    ):

        if self.account["position"] is None:

            return

        if current_price > self.account["highest_price"]:

            self.account["highest_price"] = current_price

            new_stop = current_price * (1 - trail_percent / 100)

            if new_stop > self.account["stop_loss"]:

                self.account["stop_loss"] = round(new_stop, 2)

                print(
                    f"\nTrailing Stop Updated → "
                    f"{new_stop:.2f}"
                )

                self.save()

    # ===================================================
    # Break Even
    # ===================================================

    def move_to_break_even(

        self,

        current_price,

        trigger_percent=2

    ):

        if self.account["position"] is None:

            return

        gain = (

            current_price -

            self.account["entry_price"]

        ) / self.account["entry_price"] * 100

        if gain >= trigger_percent:

            if self.account["stop_loss"] < self.account["entry_price"]:

                self.account["stop_loss"] = self.account["entry_price"]

                print("\nBreak-even Activated")

                self.save()

    # ===================================================
    # Unrealized Profit
    # ===================================================

    def unrealized_profit(

        self,

        current_price

    ):

        if self.account["position"] is None:

            return 0

        return (

            current_price -

            self.account["entry_price"]

        ) * self.account["quantity"]
            # ===================================================
    # SELL
    # ===================================================

    def sell(self, price):

        if self.account["position"] is None:
            return

        profit = (
            price - self.account["entry_price"]
        ) * self.account["quantity"]

        self.account["balance"] += profit
        self.account["total_profit"] += profit

        if profit >= 0:
            self.account["wins"] += 1
        else:
            self.account["losses"] += 1

        duration = "Unknown"

        if self.account["entry_time"]:

            start = datetime.strptime(
                self.account["entry_time"],
                "%Y-%m-%d %H:%M:%S"
            )

            duration = str(datetime.now() - start).split(".")[0]

        with open(TRADE_FILE, "a", newline="") as f:

            writer = csv.writer(f)

            writer.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "LONG",
                round(self.account["entry_price"], 2),
                round(price, 2),
                round(self.account["quantity"], 6),
                round(profit, 2),
                round(self.account["balance"], 2)
            ])

        print("\nSELL EXECUTED")
        print(f"Exit Price : {price:.2f}")
        print(f"Profit     : {profit:.2f}")
        print(f"Balance    : {self.account['balance']:.2f}")
        print(f"Duration   : {duration}")

        self.account["position"] = None
        self.account["entry_price"] = 0
        self.account["quantity"] = 0
        self.account["stop_loss"] = 0
        self.account["take_profit"] = 0
        self.account["highest_price"] = 0
        self.account["entry_time"] = ""

        self.save()

    # ===================================================
    # CHECK EXIT
    # ===================================================

    def check_exit(self, high, low):

        if self.account["position"] is None:
            return False

        if low <= self.account["stop_loss"]:

            print("\nSTOP LOSS HIT")

            self.sell(self.account["stop_loss"])

            return True

        if high >= self.account["take_profit"]:

            print("\nTAKE PROFIT HIT")

            self.sell(self.account["take_profit"])

            return True

        return False

    # ===================================================
    # OPEN POSITION INFO
    # ===================================================

    def position_info(self):

        if self.account["position"] is None:

            return None

        return {

            "position": self.account["position"],
            "entry": self.account["entry_price"],
            "quantity": self.account["quantity"],
            "stop_loss": self.account["stop_loss"],
            "take_profit": self.account["take_profit"],
            "highest_price": self.account["highest_price"],
            "entry_time": self.account["entry_time"]

        }

    # ===================================================
    # STATS
    # ===================================================

    def stats(self):

        total = (
            self.account["wins"] +
            self.account["losses"]
        )

        if total == 0:
            win_rate = 0
        else:
            win_rate = round(
                self.account["wins"] / total * 100,
                2
            )

        return {

            "balance": self.account["balance"],

            "wins": self.account["wins"],

            "losses": self.account["losses"],

            "win_rate": win_rate,

            "profit": self.account["total_profit"],

            "position": self.account["position"],

            "entry": self.account["entry_price"],

            "stop_loss": self.account["stop_loss"],

            "take_profit": self.account["take_profit"]

        }

    # ===================================================
    # RESET ACCOUNT
    # ===================================================

    def reset(self, balance=10000):

        self.account = {

            "balance": balance,

            "position": None,

            "entry_price": 0,

            "quantity": 0,

            "stop_loss": 0,

            "take_profit": 0,

            "highest_price": 0,

            "entry_time": "",

            "wins": 0,

            "losses": 0,

            "total_profit": 0

        }

        self.save()

        print("Paper account reset.")