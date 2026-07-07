from scanner.scanner import scan_market
from scanner.ranking import rank

results = scan_market()

results = rank(results)

print()

print("=" * 60)
print(" AI MULTI COIN SCANNER ")
print("=" * 60)

for coin in results:

    print(

        f"{coin['symbol']:10}",

        f"{coin['signal']:5}",

        f"{coin['score']:3}",

        f"${coin['price']:.2f}"

    )

print("=" * 60)

print()

print("BEST TRADE")

print(results[0])