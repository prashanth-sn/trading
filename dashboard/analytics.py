"""
Dashboard Analytics
"""

import pandas as pd


def trade_summary(trades):

    if len(trades) == 0:

        return {

            "wins": 0,

            "losses": 0,

            "profit": 0

        }

    df = pd.DataFrame(trades)

    wins = len(df[df["profit"] > 0])

    losses = len(df[df["profit"] <= 0])

    profit = df["profit"].sum()

    return {

        "wins": wins,

        "losses": losses,

        "profit": round(profit, 2)

    }