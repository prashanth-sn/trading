"""
AI Crypto Trading Bot V2
Paper Trading Engine
"""

import json
import os
import csv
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

    def save(self):

        with open(ACCOUNT_FILE, "w") as f:

            json.dump(
                self.account,
                f,
                indent=4
            )

    @property
    def balance(self):

        return self.account["balance"]

    @property
    def position(self):

        return self.account["position"]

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

        self.save()

        print("\nBUY EXECUTED")

        print(f"Entry       : {price:.2f}")

        print(f"Quantity    : {quantity:.6f}")

        print(f"Stop Loss   : {stop_loss:.2f}")

        print(f"Take Profit : {take_profit:.2f}")

    def sell(self, price):

        if self.account["position"] is None:

            return

        profit = (

            price -

            self.account["entry_price"]

        ) * self.account["quantity"]

        self.account["balance"] += profit

        self.account["total_profit"] += profit

        if profit >= 0:

            self.account["wins"] += 1

        else:

            self.account["losses"] += 1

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

        self.account["position"] = None

        self.account["entry_price"] = 0

        self.account["quantity"] = 0

        self.account["stop_loss"] = 0

        self.account["take_profit"] = 0

        self.save()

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

    def stats(self):

        return {

            "balance": self.account["balance"],

            "wins": self.account["wins"],

            "losses": self.account["losses"],

            "profit": self.account["total_profit"],

            "position": self.account["position"]

        }