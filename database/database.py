"""
AI Crypto Trading Bot V2
SQLite Database
"""

import sqlite3
import os

DATABASE = "storage/trading.db"


class Database:

    def __init__(self):

        if not os.path.exists("storage"):
            os.makedirs("storage")

        self.conn = sqlite3.connect(DATABASE)
        self.cursor = self.conn.cursor()

        self.create_tables()
        self.create_status_table()

    # ==================================================
    # Trades Table
    # ==================================================

    def create_tables(self):

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS trades(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            time TEXT,

            symbol TEXT,

            side TEXT,

            entry REAL,

            exit REAL,

            quantity REAL,

            profit REAL,

            balance REAL

        )
        """)

        self.conn.commit()

    # ==================================================
    # Market Status Table
    # ==================================================

    def create_status_table(self):

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS market_status(

            id INTEGER PRIMARY KEY,

            time TEXT,

            symbol TEXT,

            price REAL,

            signal TEXT,

            score INTEGER,

            reasons TEXT

        )
        """)

        self.conn.commit()

    # ==================================================
    # Add Trade
    # ==================================================

    def add_trade(

        self,
        time,
        symbol,
        side,
        entry,
        exit_price,
        quantity,
        profit,
        balance

    ):

        self.cursor.execute("""
        INSERT INTO trades(

            time,
            symbol,
            side,
            entry,
            exit,
            quantity,
            profit,
            balance

        )

        VALUES(?,?,?,?,?,?,?,?)
        """,

        (
            time,
            symbol,
            side,
            entry,
            exit_price,
            quantity,
            profit,
            balance
        )
        )

        self.conn.commit()

    # ==================================================
    # Update Market Status
    # ==================================================

    def update_status(

        self,
        time,
        symbol,
        price,
        signal,
        score,
        reasons

    ):

        self.cursor.execute("DELETE FROM market_status")

        self.cursor.execute("""
        INSERT INTO market_status(

            id,
            time,
            symbol,
            price,
            signal,
            score,
            reasons

        )

        VALUES(1,?,?,?,?,?,?)
        """,

        (
            time,
            symbol,
            price,
            signal,
            score,
            "\n".join(reasons)
        )
        )

        self.conn.commit()

    # ==================================================
    # Get Latest Status
    # ==================================================

    def get_status(self):

        self.cursor.execute("""
        SELECT *
        FROM market_status
        LIMIT 1
        """)

        return self.cursor.fetchone()

    # ==================================================
    # Get Trades
    # ==================================================

    def get_trades(self):

        self.cursor.execute("""
        SELECT *
        FROM trades
        ORDER BY id DESC
        """)

        return self.cursor.fetchall()

    # ==================================================
    # Statistics
    # ==================================================

    def total_profit(self):

        self.cursor.execute("""
        SELECT SUM(profit)
        FROM trades
        """)

        result = self.cursor.fetchone()[0]

        return result if result else 0

    def total_trades(self):

        self.cursor.execute("""
        SELECT COUNT(*)
        FROM trades
        """)

        return self.cursor.fetchone()[0]

    def win_rate(self):

        self.cursor.execute("""
        SELECT COUNT(*)
        FROM trades
        WHERE profit > 0
        """)

        wins = self.cursor.fetchone()[0]

        total = self.total_trades()

        if total == 0:
            return 0

        return round((wins / total) * 100, 2)

    # ==================================================
    # Close Database
    # ==================================================

    def close(self):

        self.conn.close()