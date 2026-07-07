import ccxt

from config import BINANCE_API_KEY, BINANCE_SECRET

exchange = ccxt.binance({
    "apiKey": BINANCE_API_KEY,
    "secret": BINANCE_SECRET,
    "enableRateLimit": True,
    "options": {
        "defaultType": "spot"
    }
})


def get_price(symbol):
    """
    Returns the latest market price.
    """
    ticker = exchange.fetch_ticker(symbol)
    return ticker["last"]


def get_ticker(symbol):
    """
    Returns complete ticker information.
    """
    return exchange.fetch_ticker(symbol)


def get_balance():
    """
    Returns account balance.
    Works only if API keys are provided.
    """
    try:
        return exchange.fetch_balance()
    except Exception:
        return {}