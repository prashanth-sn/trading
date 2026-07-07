from broker.binance import get_price
from config import SYMBOL

print("Current Price:", get_price(SYMBOL))