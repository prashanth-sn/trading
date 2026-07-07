from database.database import Database

db = Database()

db.add_trade(

    "2026-07-06 15:00",

    "BTCUSDT",

    "LONG",

    63000,

    63500,

    0.01,

    5,

    10005

)

print("Trades")

print(db.get_trades())

print()

print("Total Trades")

print(db.total_trades())

print()

print("Profit")

print(db.total_profit())

print()

print("Win Rate")

print(db.win_rate())

db.close()