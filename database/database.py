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

    def get_trades(self):

        self.cursor.execute("""

        SELECT *

        FROM trades

        ORDER BY id DESC

        """)

        return self.cursor.fetchall()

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

    def close(self):

        self.conn.close()