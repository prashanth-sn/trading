from backtest.report import generate_report

trades = [

    {"profit": 120},

    {"profit": -50},

    {"profit": 80},

    {"profit": -20},

    {"profit": 60},

    {"profit": 45},

    {"profit": -30},

    {"profit": 75}

]

report = generate_report(trades)

print()

print("=" * 60)
print(" AI CRYPTO TRADING BOT V4 ")
print(" PROFESSIONAL BACKTEST REPORT ")
print("=" * 60)

for key, value in report.items():

    print(f"{key:20}: {value}")

print("=" * 60)