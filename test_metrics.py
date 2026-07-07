from backtest.metrics import performance_metrics

trades = [

    {"profit": 120},

    {"profit": -50},

    {"profit": 80},

    {"profit": -20},

    {"profit": 60},

    {"profit": 40},

    {"profit": -30}

]

report = performance_metrics(trades)

print()

print("=" * 60)

print(" PERFORMANCE REPORT ")

print("=" * 60)

for key, value in report.items():

    print(f"{key:20} : {value}")

print("=" * 60)